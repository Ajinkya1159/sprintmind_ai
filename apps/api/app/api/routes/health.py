from fastapi import APIRouter
from sqlalchemy import text

from app.db.session import async_session_maker

router = APIRouter(prefix="/health", tags=["health"])


@router.get("")
async def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "sprintmind-api"}


@router.get("/db")
async def database_health_check() -> dict[str, str]:
    async with async_session_maker() as session:
        await session.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}
