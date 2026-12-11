from core.errors import DomainError

from domain import assets,probes


def open_ticket(conn,key,body,actor):
    bag=assets.bag(conn,key,lock=True)
    probe=probes.get(conn,body.probe_id)
    box=assets.box(conn,probe["box_id"])
    if box["cabinet_id"]!=bag["cabinet_id"]:
        raise DomainError(409,"Box and original bag must belong to the same clip cabinet")
    if probe["conservative"] is None or body.requested>probe["conservative"]:
        raise DomainError(409,"The requested strip count exceeds the conservative peel estimate")
    return conn.execute("INSERT INTO resort_tickets(bag_id,probe_id,operator_id,requested) "
                        "VALUES (%s,%s,%s,%s) RETURNING *",(key,probe["id"],actor,body.requested)).fetchone()
