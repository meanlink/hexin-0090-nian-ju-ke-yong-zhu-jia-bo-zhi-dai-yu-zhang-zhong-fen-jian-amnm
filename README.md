# 拈距 · 课用竹夹剥纸带余张重分拣

竹堤创客课将竹夹和可剥纸带按任务袋分发。旧卡只写纸盒剩下多长，会把卷边和破段算进可用余量；旧袋少一件时追加纸条也会掩盖问题。服务保存夹柜、纸带位置试剥、带误差的余段估计和原袋清点，再给出重分拣清签。数据为合成课堂演示。

| 模块 | 工作 |
|---|---|
| 夹柜和纸盒 | 登记纸带节距、盒长、纸厚和原袋号。 |
| 试剥预测 | 在一个完整纸段边界试剥，测拖拽值和破带比例，估计剩余可用段及预测误差。 |
| 原袋盘点 | 从同柜纸盒生成分拣单，按照旧袋逐个编号。发现缺件后要求做完整盘点。 |
| 清签 | 独立人员复核盘点和实际补入段数，给出签收凭证。 |

```sh
cp .env.example .env
docker compose config --quiet
docker compose up -d --build --wait
docker compose exec -T backend python -m scripts.seed_demo
```

网关 `http://127.0.0.1:18519`、直连 `19519`、数据库 `18019`。接口在 `GET /openapi.json`。viewer、operator、admin 通过 `POST /auth/login` 取得 JWT，密码依次为 `viewer-hexin-demo`、`operator-hexin-demo`、`admin-hexin-demo`。viewer 查档，operator 试剥、开票和盘点，admin 独立清签并查审计。

1. 09:00 核对 `CLIP-RACK-90` 的纸段节距 20 mm 和纸盒 `ROLL-90A`。
2. 09:10 导入 `roll90a-peel.csv`，试剥位置 140 mm、破带比例 0.14。
3. 09:20 使用保守可用范围申请五段，超保守范围的请求被拦。
4. 09:35 对 `BAG-C90` 做点数，少了 `OLD-TAB-5`。
5. 09:50 在柜底补找到原件，逐件做完整盘点；重做普通点数仍不能放行。
6. 10:06 管理员实收五个补段，确认盘点及实物数量并清签。

模型输入为剩余带长、纸厚、拖拽和破带比例，经标准化做 sklearn BayesianRidge，输出后验预测均值和标准差，用物理完整段上限截断均值。保守数量取均值减 1.96 倍标准差、向下取整且不低于零。合成种子 90，需至少 45 条历史，本例含 170 条。清点规则按真实袋内编号独立执行。

接口包括 `GET /paper-boxes`、`GET /source-bags/{id}`、`POST /paper-boxes/{id}/probes`、`GET /peel-probes/{id}`、`POST /source-bags/{id}/sort-tickets`、`POST /sort-tickets/{id}/counts`、`POST /sort-tickets/{id}/clear`。角色见 `core/access.py`、`migrations/001_core.sql` 与路由，盘点模式和签收状态见 `domain/contracts.py`、`domain/inventory_checks.py`、`migrations/030_sort_tickets.sql`、`040_clean_release.sql`。五服务为 Nginx、FastAPI、Python worker、PostgreSQL 和 Redis。开发配置见 `.env.example`，机外使用独立凭据。本地清理用 `docker compose down -v --remove-orphans`。MIT License。
