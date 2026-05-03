from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str

    # Pool config
    DB_POOL_SIZE: int = 10
    DB_MAX_OVERFLOW: int = 20
    DB_POOL_TIMEOUT: int = 30
    DB_POOL_RECYCLE: int = 1800

    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Debug
    DB_ECHO: bool = False

    # Environment
    ENV: str = "dev"

    @property
    def is_prod(self):
        return self.ENV == "prod"

    class Config:
        env_file = ".env"
        extra = "ignore"  # ignore unknown env variables


# Singleton pattern (important for performance)
@lru_cache
def get_settings():
    return Settings()


settings = get_settings()
