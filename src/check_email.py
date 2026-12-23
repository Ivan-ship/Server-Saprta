from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database.db import get_session
from repositories.check_email import CheckedEmailRepos
from database.shema import CheckEmail

router = APIRouter()

@router.post("/checked-email")
async def check_email(user: CheckEmail, session: AsyncSession = Depends(get_session)):
    repository = CheckedEmailRepos(session)
    result = await repository.checked_email(user)
    return result
