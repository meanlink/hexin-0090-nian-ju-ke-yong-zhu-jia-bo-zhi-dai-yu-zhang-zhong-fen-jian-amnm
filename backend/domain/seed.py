from random import Random


def seed(conn):
    row=conn.execute("INSERT INTO clip_cabinets(code,strip_pitch_mm) VALUES ('CLIP-RACK-90',20) "
                     "ON CONFLICT DO NOTHING RETURNING id").fetchone()
    if not row:
        return
    cid=row["id"]
    conn.execute("INSERT INTO paper_boxes(cabinet_id,code,total_mm,thickness_mm) VALUES (%s,'ROLL-90A',600,.26)",(cid,))
    bag=conn.execute("INSERT INTO source_bags(cabinet_id,code) VALUES (%s,'BAG-C90') RETURNING id",(cid,)).fetchone()
    rng=Random(90)
    records=[]
    for _ in range(170):
        length,thickness,drag,torn=rng.uniform(160,720),rng.uniform(.12,.65),rng.uniform(.05,.9),rng.uniform(0,.65)
        y=length/21-3.2*thickness-3.1*drag-10.4*torn+rng.uniform(-1.5,1.5)
        records.append((length,thickness,drag,torn,max(0,round(y))))
    with conn.cursor() as cursor:
        cursor.executemany("INSERT INTO original_bag_tabs(bag_id,serial) VALUES (%s,%s)",
                           [(bag["id"],f"OLD-TAB-{i+1}") for i in range(5)])
        cursor.executemany("INSERT INTO peel_training(length_mm,thickness_mm,drag,torn_ratio,usable) VALUES (%s,%s,%s,%s,%s)",
                           records)
