from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Kyro API"
    database_url: str = (
        "postgresql+psycopg://kyro:kyro_dev_password@localhost:5432/kyro"
    )
    auth_session_hours: int = 24 * 30

    model_config = SettingsConfigDict(env_prefix="KYRO_", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()

