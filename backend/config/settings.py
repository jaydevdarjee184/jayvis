from functools import lru_cache
from typing import Literal

from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = Field(default="JAYVIS")
    environment: Literal["development", "test", "production"] = Field(default="development")
    api_prefix: str = Field(default="/api/v1")
    llm_provider: Literal["fake", "openai"] = Field(default="fake")
    openai_api_key: str | None = Field(
        default=None,
        validation_alias=AliasChoices("OPENAI_API_KEY", "JAYVIS_OPENAI_API_KEY"),
    )
    openai_base_url: str = Field(
        default="https://api.openai.com/v1",
        validation_alias=AliasChoices("OPENAI_BASE_URL", "JAYVIS_OPENAI_BASE_URL"),
    )
    openai_model: str = Field(
        default="gpt-5.4-mini",
        validation_alias=AliasChoices("OPENAI_MODEL", "JAYVIS_OPENAI_MODEL"),
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="JAYVIS_",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
