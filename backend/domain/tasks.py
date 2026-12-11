from core.errors import DomainError

from domain import probes


def run(conn,kind,payload):
    if kind!=probes.TASK:
        raise DomainError(422,"Unknown cabinet peeling task")
    return probes.execute(conn,payload["probe_id"])
