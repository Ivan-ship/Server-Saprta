from fastapi import APIRouter, Depends
from fastapi import APIRouter, Depends
from database.shema import ChangeEmail
from sqlalchemy.ext.asyncio import AsyncSession
from database.db import get_session
from repositories.change_email import ChangeEmailRepos

router = APIRouter()

@router.put("/change-email")
async def change_email(tg_user: ChangeEmail, session: AsyncSession = Depends(get_session)):
    repository  = ChangeEmailRepos(session)
    return await repository.change_email_by_tg(tg_user)