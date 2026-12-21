from fastapi import APIRouter, HTTPException
from database.shema import EmailVerify
from src.utils.send_email import verify

router = APIRouter()

@router.post("/verify-email")
async def verify_email(data: EmailVerify):
    is_valid = await verify(data.email, data.code)

    if not is_valid:
        raise HTTPException(
            status_code=400,
            detail="Неверный или просроченный код!"
        )
    
    return {
        "success": True,
        "message": "Успешно подтвержено!"
    }