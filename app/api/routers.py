from fastapi import APIRouter

from app.api.endpoints import charity_project_router, donation_router
from app.core.constants import Tag

main_router = APIRouter()
main_router.include_router(
    charity_project_router,
    prefix='/charity_project',
    tags=[Tag.CHARITY_PROJECTS],
)
main_router.include_router(
    donation_router,
    prefix='/donation',
    tags=[Tag.DONATIONS],
)
