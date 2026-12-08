from app.core.config import Settings, clear_settings_cache, normalize_database_url


def test_normalize_postgres_schemes() -> None:
    assert normalize_database_url("postgres://u:p@h:5432/db").startswith("postgresql+psycopg2://")
    assert normalize_database_url("postgresql://u:p@h:5432/db").startswith("postgresql+psycopg2://")
    assert "postgresql+psycopg2://" in normalize_database_url(
        "postgresql+psycopg2://u:p@h:5432/db"
    )


def test_builds_url_from_postgres_pieces_when_default_localhost() -> None:
    clear_settings_cache()
    settings = Settings(
        database_url="postgresql+psycopg2://procure:procure@localhost:5432/procureresolve",
        postgres_user="procure",
        postgres_password="secret",
        postgres_db="procureresolve_infriqa_dev",
        postgres_host="db.internal",
        postgres_port=5432,
    )
    assert settings.database_url == (
        "postgresql+psycopg2://procure:secret@db.internal:5432/procureresolve_infriqa_dev"
    )
