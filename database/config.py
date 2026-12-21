from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: str
    DB_USER: str
    DB_PASS: str
    DB_NAME: str
    CORS_ORIGINS: str

    STMP_PASSWORD: str
    SMTP_HOST: str
    SMTP_PORT: int
    SMTP_USER: str

    REDIS_PASSWORD: str
    REDIS_PORT: int
    REDIS_HOST: str
    REDIS_DB: str
    REDIS_USERNAME: str

    #Погружаем с .evn
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    #Connect sting for db
    @property
    def DATABASE_URL_asyncpg(self):
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    @property
    def cors_origins(self) -> list[str]:
        return [
            origin.strip()
            for origin in self.CORS_ORIGINS.split(",")
            if origin.strip()
        ]
    


        
settings = Settings()