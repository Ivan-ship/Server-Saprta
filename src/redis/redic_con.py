from redis.asyncio import Redis
from database.config import settings

redis = Redis(
    host = settings.REDIS_HOST,
    port = settings.REDIS_PORT,
    db = settings.REDIS_DB,
    password = settings.REDIS_PASSWORD,
    username = settings.REDIS_USERNAME,
    decode_responses=True
)
