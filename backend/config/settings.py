from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = Field(default="JAYVIS")
    environment: Literal["development", "test", "production"] = Field(default="development")
    api_prefix: str = Field(default="/api/v1")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="JAYVIS_",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
