# ProcureResolve

AI-powered procurement exception detection and resolution.

> Don't just extract business documents. Resolve the problems hidden inside them.

## Phase 0 status

Foundations only:

- FastAPI backend with `/api/v1/health`
- React + TypeScript frontend
- PostgreSQL via Docker Compose
- Alembic baseline migration
- Containerized local run

Product vision and rules: [`Readme/Idea-readme.md`](Readme/Idea-readme.md)  
Concept architecture: [`Diags/concept-arch.jpg`](Diags/concept-arch.jpg)

## Quick start (Docker Compose)

Prerequisites: Docker Desktop.

```bash
docker compose up --build
```

| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend docs | http://localhost:8000/docs |
| Health | http://localhost:8000/api/v1/health |

Copy `.env.example` to `.env` when running services outside Compose.

## Local development (without full Compose UI)

```bash
# Backend
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

Postgres must be reachable at `DATABASE_URL` (Compose Postgres on port 5432 is fine).

## Repository layout

```text
frontend/          React + Vite + TypeScript
backend/           FastAPI + SQLAlchemy + Alembic
infrastructure/    docker-compose.yml + deployment notes
data/              sample documents (later phases)
docs/              architecture / API / schema / demo notes
Diags/             diagrams
Readme/            product specification
```

## Infriqa

1. Push this code to the GitHub branch linked in Infriqa Studio (often `dev`).
2. Re-scan the repository so Studio detects frontend/backend/Postgres.
3. Complete Readiness → Config & Integrations → Deploy.

**Database:** Infriqa Free Managed may not provision Postgres. Use **Supabase** (Settings → Database → URI, direct port `5432` or session pooler). Paste that value as **`DATABASE_URL`** in Ship Console → Env for this ship. Never use `localhost` / host `postgres` on Managed.

**Release / schema:** Infriqa runs `cd /app && alembic upgrade head` (root `alembic.ini` → `backend/alembic`).

See [`infrastructure/deployment.md`](infrastructure/deployment.md).


## Next phases

1. Domain data plane (vendors, PO, GRN, invoice upload/extraction)
2. Deterministic three-way matching
3. LangGraph investigation
4. Human approval + audit + dashboard
5. Hardening and Infriqa demo
