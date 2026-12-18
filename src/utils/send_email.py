import asyncio
from aiosmtplib import SMTP
from email.message import EmailMessage
from src.utils.generate_code import generated_code
from database.config import settings



async def send_message(email: str):
    message = EmailMessage()
    message["From"] = settings.SMTP_USER
    message["To"] = email
    message["Subject"] = "Вход на сайт"
    message.set_content(f"Здравствуйте! Вы запросили вход. Ваш проверочный код: {generated_code()} Если вы не делали этого запроса, просто проигнорируйте письмо. С уважением, Команда сервиса")

    smtp_client = SMTP(
        hostname=settings.SMTP_HOST,
        port=settings.SMTP_PORT,
        start_tls=True
    )

    try:
        await smtp_client.connect()

        await smtp_client.login(settings.SMTP_USER, settings.STMP_PASSWORD)
        await smtp_client.send_message(message)
        return
    finally:
        await smtp_client.quit()

