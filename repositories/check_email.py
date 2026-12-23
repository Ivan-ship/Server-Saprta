from database.model import User
from sqlalchemy import select
from fastapi import HTTPException

class CheckedEmailRepos:
    def __init__(self, session):
        self.session = session

    async def checked_email(self, tg_user):
        smtp = select(User).where(User.id == tg_user.id)
        res = await self.session.execute(smtp)
        user  = res.scalar_one_or_none()

        if user.email is not None:
            return {
                "user_found": True,
                "email_provided": True,
                "message": "Email уже добавлен!"
            }
        user.email = tg_user.email

        await self.session.commit()
        await self.session.refresh(user)

        return {
            "user_found": True,
            "email_provided": True,
            "message": "Email успешно добавлен!"
        }