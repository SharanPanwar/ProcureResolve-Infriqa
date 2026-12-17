from functools import lru_cache
from urllib.parse import parse_qsl, quote_plus, urlencode, urlparse, urlunparse

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


def normalize_database_url(url: str) -> str:
    """Ensure SQLAlchemy uses the psycopg2 driver and remote SSL when needed."""
    if url.startswith("postgres://"):
        url = "postgresql+psycopg2://" + url[len("postgres://") :]
    elif url.startswith("postgresql://") and "+psycopg2" not in url:
        url = "postgresql+psycopg2://" + url[len("postgresql://") :]

    return ensure_remote_ssl(url)


def ensure_remote_ssl(url: str) -> str:
    """Append sslmode=require for Supabase / other non-local Postgres hosts."""
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    if not host or host in {"localhost", "127.0.0.1", "postgres"}:
        return url

    query = dict(parse_qsl(parsed.query, keep_blank_values=True))
    if "sslmode" not in query:
        query["sslmode"] = "require"
    return urlunparse(parsed._replace(query=urlencode(query)))


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "ProcureResolve"
    app_env: str = "development"
    api_v1_prefix: str = "/api/v1"
    database_url: str = "postgresql+psycopg2://procure:procure@localhost:5432/procureresolve"
    cors_origins: str = "http://localhost:5173,http://localhost:3000"
    upload_dir: str = "/data/uploads"

    # Managed platforms often inject discrete Postgres vars instead of DATABASE_URL.
    postgres_user: str | None = None
    postgres_password: str | None = None
    postgres_db: str | None = None
    postgres_host: str = Field(default="postgres")
    postgres_port: int = Field(default=5432)

    @model_validator(mode="after")
    def assemble_database_url(self) -> "Settings":
        self.database_url = normalize_database_url(self.database_url)

        has_pieces = bool(self.postgres_user and self.postgres_password and self.postgres_db)
        using_local_default = (
            "@localhost:" in self.database_url or "@127.0.0.1:" in self.database_url
        )

        # Prefer explicit non-local DATABASE_URL; otherwise build from POSTGRES_*.
        if has_pieces and using_local_default:
            user = quote_plus(self.postgres_user or "")
            password = quote_plus(self.postgres_password or "")
            host = self.postgres_host or "postgres"
            db = self.postgres_db or "procureresolve"
            self.database_url = (
                f"postgresql+psycopg2://{user}:{password}@{host}:{self.postgres_port}/{db}"
            )
        elif has_pieces and not self.database_url:
            user = quote_plus(self.postgres_user or "")
            password = quote_plus(self.postgres_password or "")
            self.database_url = (
                f"postgresql+psycopg2://{user}:{password}"
                f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
            )

        self.database_url = ensure_remote_ssl(self.database_url)
        return self

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()


def clear_settings_cache() -> None:
    get_settings.cache_clear()
