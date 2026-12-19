from fastapi import APIRouter, Depends
from repositories.user_by_email import UserEmail
from database.shema import EmailRequest
from sqlalchemy.ext.asyncio import AsyncSession
from database.db import get_session
from src.utils.send_email import send_message

router = APIRouter()

@router.post("/user-email")
async def email_user(tg_user: EmailRequest, session: AsyncSession = Depends(get_session)):
    repository = UserEmail(session)
    user = await repository.user_by_email(tg_user.email)
    
    if user is None:
        return {
            "email_provided": False,
            "message": "Email не указан"
        }

    await send_message(user.email)         
    return {
        "user_found": True,
        "user":{
            "id": user.id,
            "email": user.email
        }
    }
