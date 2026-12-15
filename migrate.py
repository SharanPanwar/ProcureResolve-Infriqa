#!/usr/bin/env python3
"""Repo-root release entrypoint so Infriqa can run migrations from the project root."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parent / "backend"
MIGRATE_SCRIPT = BACKEND_ROOT / "scripts" / "migrate.py"


def main() -> int:
    if not MIGRATE_SCRIPT.exists():
        print(f"ERROR: missing {MIGRATE_SCRIPT}", file=sys.stderr)
        return 1
    return subprocess.call([sys.executable, str(MIGRATE_SCRIPT)], cwd=str(BACKEND_ROOT))


if __name__ == "__main__":
    raise SystemExit(main())


#this is for the backend migration