from fastapi import FastAPI

from app.api.routes import health
from app.core.config import settings


def create_app() -> FastAPI:
    app = FastAPI(
        title="SprintMind API",
        version="0.1.0",
        docs_url="/docs" if settings.api_env != "production" else None,
        redoc_url="/redoc" if settings.api_env != "production" else None,
    )
    app.include_router(health.router)
    return app


app = create_app()
