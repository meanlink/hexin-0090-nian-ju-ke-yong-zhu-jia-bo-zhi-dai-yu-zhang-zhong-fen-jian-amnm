from core.errors import DomainError
from core.jobs import enqueue

from domain import assets,bayesian_peel

TASK="estimate_peel_capacity"


def get(conn,key):
    row=conn.execute("SELECT * FROM peel_probes WHERE id=%s",(key,)).fetchone()
    if not row:
        raise DomainError(404,"Peel location not found")
    return row


def submit(conn,key,body):
    box=assets.box(conn,key)
    if body.at_mm>=box["total_mm"] or body.at_mm%box["strip_pitch_mm"]:
        raise DomainError(422,"Probe must land on a complete strip pitch inside the box")
    job=enqueue(conn,TASK,{})
    row=conn.execute("INSERT INTO peel_probes(box_id,job_id,at_mm,drag,torn_ratio) VALUES (%s,%s,%s,%s,%s) RETURNING *",
                     (key,job["id"],body.at_mm,body.drag,body.torn_ratio)).fetchone()
    conn.execute("UPDATE jobs SET payload=jsonb_build_object('probe_id',%s::bigint) WHERE id=%s",(row["id"],job["id"]))
    return row


def execute(conn,key):
    probe=get(conn,key)
    box=assets.box(conn,probe["box_id"])
    length=box["total_mm"]-probe["at_mm"]
    predictors={**probe,"length_mm":length,"thickness_mm":box["thickness_mm"]}
    training=conn.execute("SELECT * FROM peel_training ORDER BY id").fetchall()
    if len(training)<45:
        raise DomainError(409,"Peeling calibration needs at least 45 known strip counts")
    mean,sigma,safe=bayesian_peel.estimate(training,predictors,length//box["strip_pitch_mm"])
    return conn.execute(
        "UPDATE peel_probes SET available_mean=%s,predict_std=%s,conservative=%s,trainer_count=%s WHERE id=%s RETURNING *",
        (mean,sigma,safe,len(training),key),
    ).fetchone()
