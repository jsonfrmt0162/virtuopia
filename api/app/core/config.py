from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Virtuopia API"
    api_prefix: str = "/api"
    database_url: str = "postgresql+psycopg://virtuopia_user:virtuopia_password@localhost:5434/virtuopia"
    secret_key: str = "change-me"
    access_token_expire_minutes: int = 1440
    frontend_url: str = "http://localhost:5173"
    platform_fee_percent: float = 10.0
    admin_email: str = "admin@virtuopia.test"
    admin_password: str = "Admin123!"
    admin_name: str = "Virtuopia Administrator"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
