# Deployment notes

## Local (Docker Compose)

From the repository root:

```bash
docker compose up --build
```

- Frontend: http://localhost:3000
- Backend API docs: http://localhost:8000/docs
- Health: http://localhost:8000/api/v1/health

### Run migrations locally

```bash
cd backend
python scripts/migrate.py
# or from repo root:
python migrate.py
```

## Infriqa Managed

1. Push this repository to the branch linked in Infriqa Studio (`dev` if that is the app env branch).
2. Re-scan / refresh topology.
3. Complete **Readiness** and **Config & Integrations**.
4. Deploy (Ship Console → Start deploy).

### Release command (schema apply)

Infriqa Managed runs this inside the app container:

```bash
cd /app && alembic upgrade head
```

Root `alembic.ini` sets `script_location = backend/alembic` and `prepend_sys_path = backend`
so that command works without `cd backend`.

Also available:

```bash
python migrate.py          # repo-root helper
cd backend && python scripts/migrate.py
```

Declared in:

- Root `alembic.ini` (required for Infriqa RELEASE)
- `Procfile` → `release: alembic upgrade head`
- `infriqa.yaml` → `release.command`


### Required Config & Integrations values

| Key | Notes |
|---|---|
| `DATABASE_URL` | Managed DSN for `procureresolve_infriqa_dev` (preferred). Host must **not** be `localhost`. |
| `POSTGRES_USER` | e.g. from Infriqa DB panel |
| `POSTGRES_PASSWORD` | matching password |
| `POSTGRES_DB` | e.g. `procureresolve_infriqa_dev` |
| `POSTGRES_HOST` | Managed Postgres hostname (if not embedded in `DATABASE_URL`) |
| `UPLOAD_DIR` | `/data/uploads` |
| `CORS_ORIGINS` | Managed frontend URL(s) |
| `VITE_API_BASE_URL` | Public backend URL (not `localhost`) |

Leave Compose-scraped noise empty: `healthcheck`, `interval`, `timeout`, `retries`, `context`, `condition`, `args`.

If RELEASE fails at “Applying database schema”, confirm `DATABASE_URL` / `POSTGRES_*` point at the Managed instance, then redeploy.

Do not assume Free BETA includes every capability. Verify Postgres, persistent storage, secrets, logs/health, and model egress before relying on them.

## Secrets

Never commit real credentials. Use `.env.example` as the template and inject production values through Infriqa.
