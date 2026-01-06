"""
Shared dependencies for API endpoints.

This module provides dependency injection for services and repositories.
"""

from sqlalchemy.ext.asyncio import AsyncSession

from src.config.database import get_database_session
from src.repositories.tag_repository import TagRepository
from src.services.tag_service import TagService


async def get_tag_repository(
    session: AsyncSession = get_database_session,
) -> TagRepository:
    """
    Dependency to get TagRepository instance.

    Args:
        session: Database session from dependency

    Returns:
        TagRepository instance
    """
    return TagRepository(session)


async def get_tag_service(
    tag_repository: TagRepository = get_tag_repository,
) -> TagService:
    """
    Dependency to get TagService instance.

    Args:
        tag_repository: TagRepository from dependency

    Returns:
        TagService instance
    """
    return TagService(tag_repository)
