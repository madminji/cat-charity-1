from datetime import datetime
from typing import Annotated, List

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.validators import (
    check_charity_project_exists,
    check_name_duplicate,
    check_project_before_delete,
    check_project_before_edit,
)
from app.core.db import get_async_session
from app.crud.charity_project import charity_project_crud
from app.crud.donation import donation_crud
from app.models.charity_project import CharityProject
from app.schemas.charity_project import (CharityProjectCreate,
                                         CharityProjectDB,
                                         CharityProjectUpdate)
from app.services.investment import invest

router = APIRouter()
SessionDep = Annotated[AsyncSession, Depends(get_async_session)]


@router.get(
    '/',
    response_model=List[CharityProjectDB],
    summary='Список проектов',
    response_description='Список всех целевых проектов.',
)
async def get_all_charity_projects(
        session: SessionDep,
):
    all_charity_projects = await charity_project_crud.get_multi(session)
    return all_charity_projects


@router.post(
    '/',
    response_model=CharityProjectDB,
    summary='Создать проект',
    response_description='Созданный целевой проект.',
)
async def create_charity_project(
        project_in: CharityProjectCreate,
        session: SessionDep,
):
    await check_name_duplicate(project_in.name, session)
    donations = await donation_crud.get_not_fully_invested(session)
    new_project = CharityProject(
        **project_in.model_dump(),
        invested_amount=0,
    )

    session.add(new_project)
    invest(new_project, donations)

    await session.commit()
    await session.refresh(new_project)
    return new_project


@router.patch(
    '/{project_id}',
    response_model=CharityProjectDB,
    summary='Редактировать проект',
    response_description='Обновлённый целевой проект.',
)
async def update_charity_project(
        project_id: int,
        obj_in: CharityProjectUpdate,
        session: SessionDep,
):
    project = await check_charity_project_exists(project_id, session)
    check_project_before_edit(project, obj_in)

    if obj_in.name is not None and obj_in.name != project.name:
        await check_name_duplicate(obj_in.name, session)

    update_data = obj_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(project, field, value)

    if project.full_amount == project.invested_amount:
        project.fully_invested = True
        project.close_date = datetime.now()

    session.add(project)
    await session.commit()
    await session.refresh(project)
    return project


@router.delete(
    '/{project_id}',
    response_model=CharityProjectDB,
    summary='Удалить проект',
    response_description='Удалённый целевой проект.',
)
async def delete_charity_project(
        project_id: int,
        session: SessionDep,
):
    project = await check_charity_project_exists(project_id, session)
    check_project_before_delete(project)
    return await charity_project_crud.remove(project, session)
