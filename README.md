# SprintMind AI

Production-grade AI-powered Jira-like task manager portfolio project.

This repository is intentionally scaffolded as a clean monorepo. It includes a Next.js frontend shell, a FastAPI backend, PostgreSQL local development, and Alembic migration setup.

## Structure

```text
apps/
  api/      FastAPI backend
  web/      Next.js App Router frontend
infra/
  docker/   Docker-related files
docker-compose.yml
```

## Prerequisites

- Docker Desktop
- Node.js 20+ for local frontend development outside Docker
- Python 3.12+ for local backend development outside Docker

## Local Development

Start PostgreSQL and the API:

```bash
docker compose up --build
```

Run database migrations:

```bash
docker compose exec api alembic upgrade head
```

The API runs at:

```text
http://localhost:8000
```

## Frontend

Install dependencies and start the Next.js app:

```bash
cd apps/web
npm install
npm run dev
```

The web app runs at:

```text
http://localhost:3000
```

## Backend Health Checks

Verify the API process is healthy:

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{"status":"ok","service":"sprintmind-api"}
```

Verify the API can reach PostgreSQL:

```bash
curl http://localhost:8000/health/db
```

Expected response:

```json
{"status":"ok","database":"connected"}
```

## Backend Commands

From `apps/api`:

```bash
pip install -e ".[dev]"
alembic upgrade head
uvicorn app.main:app --reload
pytest
```

Use `DATABASE_URL` to point the API and Alembic at PostgreSQL:

```bash
DATABASE_URL=postgresql+asyncpg://sprintmind:sprintmind@localhost:5432/sprintmind
```
