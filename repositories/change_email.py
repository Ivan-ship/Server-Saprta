from database.model import User
from sqlalchemy import select

class ChangeEmailRepos:
    def __init__(self, session):
        self.session = session

    async def change_email_by_tg(self, tg_user):
        request = select(User).where(User.id == tg_user.id)
        res = await self.session.execute(request)
        user = res.scalar_one_or_none()

        if user is None:
            return {
                "user_fount":False,
                "email_changed": False,
                "message": "Пользователь не найден"
            }

        if user.email is None:
            return{
                "user_fount":True,
                "email_changed": False,
                "message": "Сначала добавьте email"
            }

        user.email = tg_user.email
        await self.session.commit()
        await self.session.refresh(user)

        return{
            "user_fount":True,
            "email_changed": True,
            "message": "Email успешно изменен!"
        }