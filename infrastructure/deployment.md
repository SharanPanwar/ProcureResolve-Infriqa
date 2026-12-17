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

## Database for Infriqa (Supabase)

Infriqa Free Managed often **does not** expose hosted Postgres credentials. Use **Supabase** as the Postgres provider:

1. Create a project at [supabase.com](https://supabase.com).
2. **Settings → Database → Connection string → URI**.
3. Prefer **Direct** (`db.<ref>.supabase.co:5432`) or **Session** pooler for Alembic.
4. Do **not** use Transaction pooler for `alembic upgrade head` (RELEASE).
5. URL-encode special characters in the password.
6. Paste into Ship Console as `DATABASE_URL`, e.g.:

```text
postgresql+psycopg2://postgres:YOUR_PASSWORD@db.YOUR_REF.supabase.co:5432/postgres
```

The app normalizes `postgres://` / `postgresql://` to `postgresql+psycopg2://` and adds `sslmode=require` for remote hosts.

## Infriqa Managed

1. Push this repository to the branch linked in Infriqa Studio.
2. Re-scan / refresh topology.
3. Complete **Readiness** and **Config & Integrations**.
4. In Ship Console → **Env for this ship**, set at least:
   - `DATABASE_URL` — Supabase direct/session URI (required)
   - `CORS_ORIGINS` — Managed frontend origin(s) when known
   - `UPLOAD_DIR` — `/data/uploads`
   - `VITE_API_BASE_URL` — public API URL if the SPA is not same-origin proxied
5. Deploy (Ship Console → Start deploy).

Leave Compose-scraped noise empty: `healthcheck`, `interval`, `timeout`, `retries`, `context`, `condition`, `args`.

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
| `DATABASE_URL` | **Supabase** direct/session DSN (preferred). Host must **not** be `localhost` or `postgres`. |
| `POSTGRES_USER` / `PASSWORD` / `DB` / `HOST` | Optional alternative to a full URL |
| `UPLOAD_DIR` | `/data/uploads` |
| `CORS_ORIGINS` | Managed frontend URL(s) |
| `VITE_API_BASE_URL` | Public backend URL (not `localhost`) |

If RELEASE fails at “Applying database schema”, confirm `DATABASE_URL` reaches Supabase (SSL, password encoding, not transaction pooler), then redeploy.

## Secrets

Never commit real credentials. Use `.env.example` as the template and inject production values through Infriqa Ship Console / Secrets.
