from fastapi import APIRouter,Depends

from core.access import allow
from core.db import transaction
from domain import inventory_checks,requests,ticket_store
from domain.contracts import BagCount,CleanSign,Ticket

router=APIRouter(tags=["Sorting and clean bag receipt"])


@router.post("/source-bags/{key}/sort-tickets",status_code=201)
def order(key:int,body:Ticket,user=Depends(allow("operator"))):
    with transaction() as conn:
        return requests.open_ticket(conn,key,body,user["id"])


@router.get("/sort-tickets/{key}")
def detail(key:int,_user=Depends(allow())):
    with transaction() as conn:
        return ticket_store.detail(conn,key)


@router.post("/sort-tickets/{key}/counts",status_code=201)
def report(key:int,body:BagCount,user=Depends(allow("operator"))):
    with transaction() as conn:
        return inventory_checks.record(conn,key,body,user["id"])


@router.post("/sort-tickets/{key}/clear",status_code=201)
def sign(key:int,body:CleanSign,user=Depends(allow("admin"))):
    with transaction() as conn:
        return inventory_checks.sign(conn,key,body,user["id"])
