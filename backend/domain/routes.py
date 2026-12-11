from fastapi import APIRouter

from domain import peel_routes,sort_routes

router=APIRouter()
router.include_router(peel_routes.router)
router.include_router(sort_routes.router)
