# Architecture

See `Diags/concept-arch.jpg` for the concept architecture diagram and `Readme/Idea-readme.md` for the full product specification.

## Phase 0 runtime

- **frontend** — React SPA (Vite + TypeScript + Tailwind)
- **backend** — FastAPI (`/api/v1`)
- **postgres** — PostgreSQL 16
- **uploads volume** — persistent document storage placeholder

AI workflow (LangGraph), three-way matching, and domain entities arrive in later phases.
