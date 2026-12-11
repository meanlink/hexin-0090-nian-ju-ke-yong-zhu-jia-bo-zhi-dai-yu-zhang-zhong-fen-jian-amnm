from core.errors import DomainError

from domain import assets,ticket_store


def record(conn,key,body,actor):
    ticket=ticket_store.get(conn,key,lock=True)
    if ticket["state"]=="signed":
        raise DomainError(409,"The signed cabinet bag is sealed")
    if ticket["state"]=="recount" and body.mode!="full":
        raise DomainError(409,"A missing original must be followed by a full count")
    expected=set(assets.serials(conn,ticket["bag_id"]))
    thus=set(body.seen)
    if len(thus)!=len(body.seen) or not thus<=expected:
        raise DomainError(422,"Count only distinct original serials from this bag")
    missing=sorted(expected-thus)
    report=conn.execute(
        "INSERT INTO bag_counts(ticket_id,mode,inspector_id,seen_serials,missing_serials) VALUES (%s,%s,%s,%s,%s) RETURNING *",
        (key,body.mode,actor,sorted(thus),missing),
    ).fetchone()
    conn.execute("UPDATE resort_tickets SET state=%s WHERE id=%s",("recount" if missing else "ready",key))
    return report


def sign(conn,key,body,actor):
    ticket=ticket_store.get(conn,key,lock=True)
    report=ticket_store.last_count(conn,key)
    if ticket["state"]!="ready" or report is None or actor==report["inspector_id"]:
        raise DomainError(409,"Clear signing needs a complete bag inventory from a separate person")
    if body.picked_segments!=ticket["requested"]:
        raise DomainError(409,"The resupplied paper count disagrees with the approved sort ticket")
    output=conn.execute("INSERT INTO clean_bag_signs(ticket_id,count_id,reviewer_id,picked_segments) "
                        "VALUES (%s,%s,%s,%s) RETURNING *",(key,report["id"],actor,body.picked_segments)).fetchone()
    conn.execute("UPDATE resort_tickets SET state='signed' WHERE id=%s",(key,))
    return output
