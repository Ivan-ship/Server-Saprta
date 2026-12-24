from fastapi import APIRouter, Depends, Query
from repositories.about_user import AboutUser
from database.shema import User
from sqlalchemy.ext.asyncio import AsyncSession
from database.db import get_session
from pydantic import EmailStr

router = APIRouter()

@router.get("/users/by-email")
async def about_user_by_email(email: EmailStr = Query(...), session: AsyncSession = Depends(get_session)):
    repository = AboutUser(session)
    return await repository.about_user_by_email(email)


@router.get("/users/{tg_id}")
async def about_account(tg_id: int, session: AsyncSession = Depends(get_session)):
    repository = AboutUser(session)
    user = await repository.about_user(tg_id)
    return user
