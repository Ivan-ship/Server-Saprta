from fastapi import FastAPI
from sqlalchemy import text
from database.db import async_engine
from auth.create_user import router as create_user
from auth.log_email import router as user_email
from src.about_account import router as about_account
from cors.cors_origin import setup_cors
from auth.verify_code import router as verification
from src.check_email import router as email
from src.about_account import router as about_user_by_email
from src.change_email import router as change_email

app = FastAPI()

setup_cors(app)

app.include_router(create_user)
app.include_router(about_account)
app.include_router(user_email)
app.include_router(verification)
app.include_router(email)
app.include_router(about_user_by_email)
app.include_router(change_email)


@app.get("/")
def root():
    return {"Hello world!"}