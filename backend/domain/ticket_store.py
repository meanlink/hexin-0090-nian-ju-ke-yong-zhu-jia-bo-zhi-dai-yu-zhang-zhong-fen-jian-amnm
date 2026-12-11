from core.errors import DomainError


def get(conn,key,*,lock=False):
    row=conn.execute("SELECT * FROM resort_tickets WHERE id=%s"+(" FOR UPDATE" if lock else ""),(key,)).fetchone()
    if not row:
        raise DomainError(404,"Bag re-sort request not found")
    return row


def last_count(conn,key):
    return conn.execute("SELECT * FROM bag_counts WHERE ticket_id=%s ORDER BY id DESC LIMIT 1",(key,)).fetchone()


def detail(conn,key):
    return {**get(conn,key),"counts":conn.execute("SELECT * FROM bag_counts WHERE ticket_id=%s ORDER BY id",(key,)).fetchall(),
            "signoff":conn.execute("SELECT * FROM clean_bag_signs WHERE ticket_id=%s",(key,)).fetchone()}
