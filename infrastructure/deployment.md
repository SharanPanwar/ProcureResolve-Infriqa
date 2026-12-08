# Deployment notes

## Local (Docker Compose)

From the repository root:

```bash
docker compose up --build
```

- Frontend: http://localhost:3000
- Backend API docs: http://localhost:8000/docs
- Health: http://localhost:8000/api/v1/health

## Infriqa Managed

1. Push this repository to the branch linked in Infriqa Studio.
2. Re-scan / refresh topology so Studio detects `frontend`, `backend`, and Postgres-related config.
3. Complete **Readiness** and **Config & Env** (secrets, DB, persistent upload storage, model endpoint when Phase 3 lands).
4. Approve the deployment plan, then **Deploy**.

Do not assume Free BETA includes every capability. Verify Postgres, persistent storage, secrets, logs/health, and model egress before relying on them.

## Secrets

Never commit real credentials. Use `.env.example` as the template and inject production values through Infriqa.
