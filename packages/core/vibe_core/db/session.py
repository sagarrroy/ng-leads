"""Database session factory for SQLModel + asyncpg."""

from __future__ import annotations

from contextlib import asynccontextmanager
from functools import lru_cache
from typing import AsyncIterator

from sqlalchemy import create_engine
from sqlmodel import Session, SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession

from ..config import settings

# Lazy engine creation so imports don't fail before DB is reachable
_sync_engine = None
_async_engine = None


def _get_sync_engine():
    global _sync_engine
    if _sync_engine is None:
        _sync_engine = create_engine(
            settings.database_url,
            echo=settings.environment == "development",
            pool_pre_ping=True,
        )
    return _sync_engine


def _get_async_engine():
    global _async_engine
    if _async_engine is None:
        async_url = settings.database_url.replace("postgresql://", "postgresql+asyncpg://")
        _async_engine = create_engine(
            async_url,
            echo=settings.environment == "development",
            pool_pre_ping=True,
            pool_size=5,
            max_overflow=10,
        )
    return _async_engine


def create_db_and_tables() -> None:
    """Create all tables. Call once on startup."""
    SQLModel.metadata.create_all(_get_sync_engine())


def get_session() -> Session:
    """Sync session for scripts / Celery tasks."""
    return Session(_get_sync_engine())


async def get_async_session() -> AsyncIterator[AsyncSession]:
    """Async session for FastAPI route handlers."""
    async with AsyncSession(_get_async_engine()) as session:
        yield session


@asynccontextmanager
async def async_session() -> AsyncIterator[AsyncSession]:
    """Context manager for async sessions outside of FastAPI."""
    async with AsyncSession(_get_async_engine()) as session:
        yield session
