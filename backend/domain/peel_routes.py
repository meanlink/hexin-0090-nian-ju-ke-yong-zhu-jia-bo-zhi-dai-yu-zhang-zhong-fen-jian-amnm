from fastapi import APIRouter,Depends

from core.access import allow
from core.db import transaction
from domain import assets,probes
from domain.contracts import Probe

router=APIRouter(tags=["Cabinets and strip probes"])


@router.get("/paper-boxes")
def boxes(_user=Depends(allow())):
    with transaction() as conn:
        return conn.execute("SELECT * FROM paper_boxes ORDER BY code").fetchall()


@router.get("/source-bags")
def bags(_user=Depends(allow())):
    with transaction() as conn:
        return conn.execute("SELECT * FROM source_bags ORDER BY code").fetchall()


@router.get("/source-bags/{key}")
def bag(key:int,_user=Depends(allow())):
    with transaction() as conn:
        return {**assets.bag(conn,key),"expected":assets.serials(conn,key)}


@router.post("/paper-boxes/{key}/probes",status_code=202)
def measure(key:int,body:Probe,_user=Depends(allow("operator"))):
    with transaction() as conn:
        return probes.submit(conn,key,body)


@router.get("/peel-probes/{key}")
def probe(key:int,_user=Depends(allow())):
    with transaction() as conn:
        return probes.get(conn,key)
