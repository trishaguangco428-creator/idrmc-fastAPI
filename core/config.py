from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./idrms.db"
    SECRET_KEY: str = "idrms-secret-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    DJANGO_API_URL: str = "http://localhost:8000"

    class Config:
        env_file = ".env"

settings = Settings()