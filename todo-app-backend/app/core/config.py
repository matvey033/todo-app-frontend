from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    cors_allow_origins: list[str]
    redis_url: str
    cache_ttl_sec: int
    cache_tasks_key: str


def get_settings() -> Settings:
    return Settings(
        DATABASE_URL="postgresql+psycopg://postgres:admin@127.0.0.1:15432/postgres",  # Localhost
        # DATABASE_URL="postgresql+psycopg://postgres:admin@postgres:5432/postgres",
        cors_allow_origins=["http://localhost:3000"],
        redis_url="redis://localhost:6380/0",
        cache_ttl_sec=3600,
        cache_tasks_key="cache:tasks",
    )
