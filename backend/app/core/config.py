from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    database_url: str = "postgresql://mandados:mandados_secret_change_me@db:5432/mandados_intel"
    redis_url: str = "redis://redis:6379/0"
    secret_key: str = "dev-secret-key-change-in-production-min-32-chars"
    debug: bool = True
    cookie_secure: bool = False
    session_cookie_name: str = "session"
    session_ttl_seconds: int = 86400
    rate_limit_login_ip: int = 10
    rate_limit_login_account: int = 5
    account_lockout_threshold: int = 5
    account_lockout_minutes: int = 15
    cookie_httponly: bool = True
    cookie_samesite: str = "lax"

    class Config:
        env_file = ".env"


@lru_cache
def get_settings() -> Settings:
    return Settings()
