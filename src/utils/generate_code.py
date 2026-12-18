import secrets
from src.redis.redic_con import redis

async def generated_code(email: str) -> str:
    code = f"{secrets.randbelow(1_000_000):06d}"

    await redis.set(
        f"verification:{email}", 
        code,
        ex=60
    )
    return code