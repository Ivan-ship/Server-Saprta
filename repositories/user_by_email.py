from database.model import User
from sqlalchemy import select
from fastapi import HTTPException

class UserEmail:
    def __init__(self, session):
        self.session = session

    async def user_by_email(self, user_email: str):
        smtp = select(User).where(User.email == user_email)
        res = await self.session.execute(smtp)
        user = res.scalar_one_or_none()
        return user

