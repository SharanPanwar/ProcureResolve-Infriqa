#!/usr/bin/env python3
"""Apply Alembic migrations. Used as the Infriqa / PaaS release command."""

from __future__ import annotations

import sys
from pathlib import Path

from alembic import command
from alembic.config import Config

BACKEND_ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    if str(BACKEND_ROOT) not in sys.path:
        sys.path.insert(0, str(BACKEND_ROOT))

    alembic_ini = BACKEND_ROOT / "alembic.ini"
    if not alembic_ini.exists():
        print(f"ERROR: alembic.ini not found at {alembic_ini}", file=sys.stderr)
        return 1

    from app.core.config import clear_settings_cache, get_settings

    clear_settings_cache()
    settings = get_settings()
    print(f"Running migrations against database host from DATABASE_URL/POSTGRES_* …")
    print(f"APP_ENV={settings.app_env}")

    cfg = Config(str(alembic_ini))
    cfg.set_main_option("sqlalchemy.url", settings.database_url.replace("%", "%%"))
    command.upgrade(cfg, "head")
    print("Migrations applied successfully (alembic upgrade head).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
