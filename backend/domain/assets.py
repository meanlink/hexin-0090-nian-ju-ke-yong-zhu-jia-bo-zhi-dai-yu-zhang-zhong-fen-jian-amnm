from core.errors import DomainError


def box(conn,key):
    row=conn.execute("SELECT b.*,c.strip_pitch_mm FROM paper_boxes b JOIN clip_cabinets c ON c.id=b.cabinet_id "
                     "WHERE b.id=%s",(key,)).fetchone()
    if not row:
        raise DomainError(404,"Paper strip box not found")
    return row


def bag(conn,key,*,lock=False):
    row=conn.execute("SELECT * FROM source_bags WHERE id=%s"+(" FOR UPDATE" if lock else ""),(key,)).fetchone()
    if not row:
        raise DomainError(404,"Original task bag not found")
    return row


def serials(conn,key):
    return [row["serial"] for row in conn.execute("SELECT serial FROM original_bag_tabs WHERE bag_id=%s ORDER BY serial",(key,))]
