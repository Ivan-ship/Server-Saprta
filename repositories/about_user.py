from database.model import User
from sqlalchemy import select
from fastapi import HTTPException

class AboutUser:
    def __init__(self, session):
        self.session = session

    async def about_user(self, tg_id: int):
        stmp = select(User).where(User.id == tg_id)
        res = await self.session.execute(stmp)
        user = res.scalar_one_or_none()
        if user is None:
            raise HTTPException(
                status_code=404,
                detail="Данный пользователь не найден!"
            )

        return self._user_data(user)

    async def about_user_by_email(self, email: str):
        stmp = select(User).where(User.email == email)
        res = await self.session.execute(stmp)
        user = res.scalar_one_or_none()

        if user is None:
            raise HTTPException(
                status_code=404,
                detail="Пользователь с данныйм email не найден!"
            )
        return self._user_data(user)

    @staticmethod
    def _user_data(user):
        return{
            "id": user.id,
            "first_name": user.first_name,
            "username": user.username,
            "email": user.email
        } 