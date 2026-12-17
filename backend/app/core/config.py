from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = 'ExpenseFlow'
    DATABASE_URL: str
    GEMINI_API_KEY: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REDIS_URL: str = "redis://localhost:6379/0"
    AI_INSIGHTS_CACHE_TTL: int = 3600

    model_config = SettingsConfigDict(
        env_file = '.env',
        env_file_encoding="utf-8",
        case_sensitive=True
    )

settings = Settings()