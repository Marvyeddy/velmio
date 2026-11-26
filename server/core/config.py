from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, SecretStr
from pathlib import Path
from functools import lru_cache

ENV_FILE = Path(__file__).resolve().parents[1] / ".env"


class Settings(BaseSettings):
    DATABASE_URL: str = Field(..., alias="DATABASE_URL")
    TEST_DATABASE_URL: str | None = Field(default=None, alias="TEST_DATABASE_URL")
    LANGGRAPH_URL: str = Field(..., alias="LANGGRAPH_URL")
    MAIL_USERNAME: str = Field(..., alias="MAIL_USERNAME")
    MAIL_PASSWORD: SecretStr = Field(..., alias="MAIL_PASSWORD")
    MAIL_FROM: str = Field(..., alias="MAIL_FROM")
    JWT_KEY: str = Field(..., alias="JWT_KEY")
    FRONTEND_URL: str = Field(..., alias="FRONTEND_URL")
    JWT_ALG: str = Field(..., alias="JWT_ALG")
    REDIS_URL: str = Field(..., alias="REDIS_URL")
    COOKIE_SECURE: bool = Field(default=False, alias="COOKIE_SECURE")
    GOOGLE_API_KEY: str = Field(..., alias="GOOGLE_API_KEY")
    TAVILY_API_KEY: str = Field(..., alias="TAVILY_API_KEY")
    CLOUDINARY_CLOUD_NAME: str = Field(..., alias="CLOUDINARY_CLOUD_NAME")
    CLOUDINARY_API_KEY: str = Field(..., alias="CLOUDINARY_API_KEY")
    CLOUDINARY_API_SECRET: str = Field(..., alias="CLOUDINARY_API_SECRET")
    PINECONE_API_KEY: str = Field(..., alias="PINECONE_API_KEY")
    PINECONE_INDEX_NAME: str = Field(..., alias="PINECONE_INDEX_NAME")
    CELERY_BROKER_URL: str = Field(..., alias="CELERY_BROKER_URL")

    model_config = SettingsConfigDict(
        env_file=ENV_FILE, env_file_encoding="utf-8", extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


config = get_settings()
