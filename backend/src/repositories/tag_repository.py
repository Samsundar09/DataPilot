"""
Tag repository for tag-specific database operations.
"""

from typing import Optional

from sqlalchemy import select, or_
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.tag import Tag
from src.utils.exceptions import DatabaseException

from .base_repository import BaseRepository


class TagRepository(BaseRepository[Tag]):
    """
    Repository for Tag model operations.

    Extends BaseRepository with tag-specific query methods.
    """

    def __init__(self, session: AsyncSession) -> None:
        """
        Initialize TagRepository.

        Args:
            session: Database session
        """
        super().__init__(Tag, session)

    async def search_tags(
        self,
        query: Optional[str] = None,
        rig_id: Optional[str] = None,
        category: Optional[str] = None,
        data_type: Optional[str] = None,
    ) -> list[Tag]:
        """
        Search tags with optional filters.

        Args:
            query: Search query (searches name and description)
            rig_id: Filter by rig ID
            category: Filter by category
            data_type: Filter by data type

        Returns:
            List of matching tags

        Raises:
            DatabaseException: If query fails
        """
        try:
            stmt = select(Tag)

            # Apply filters
            if query:
                search_pattern = f"%{query}%"
                stmt = stmt.where(
                    or_(
                        Tag.name.ilike(search_pattern),
                        Tag.description.ilike(search_pattern),
                    )
                )

            if rig_id:
                stmt = stmt.where(Tag.rig_id == rig_id)

            if category:
                stmt = stmt.where(Tag.category == category)

            if data_type:
                stmt = stmt.where(Tag.data_type == data_type)

            result = await self.session.execute(stmt)
            return list(result.scalars().all())

        except Exception as e:
            raise DatabaseException(
                "Failed to search tags",
                details={
                    "query": query,
                    "rig_id": rig_id,
                    "category": category,
                    "data_type": data_type,
                    "error": str(e),
                },
            ) from e

    async def get_tags_by_category(self, rig_id: str, category: str) -> list[Tag]:
        """
        Get all tags for a specific rig and category.

        Args:
            rig_id: Rig identifier
            category: Tag category

        Returns:
            List of tags

        Raises:
            DatabaseException: If query fails
        """
        try:
            stmt = select(Tag).where(Tag.rig_id == rig_id, Tag.category == category)
            result = await self.session.execute(stmt)
            return list(result.scalars().all())

        except Exception as e:
            raise DatabaseException(
                "Failed to get tags by category",
                details={"rig_id": rig_id, "category": category, "error": str(e)},
            ) from e

    async def get_categories(self, rig_id: Optional[str] = None) -> list[str]:
        """
        Get all unique tag categories.

        Args:
            rig_id: Optional rig ID to filter by

        Returns:
            List of unique category names

        Raises:
            DatabaseException: If query fails
        """
        try:
            stmt = select(Tag.category).distinct()

            if rig_id:
                stmt = stmt.where(Tag.rig_id == rig_id)

            result = await self.session.execute(stmt)
            categories = [cat for cat in result.scalars().all() if cat is not None]
            return sorted(categories)

        except Exception as e:
            raise DatabaseException(
                "Failed to get tag categories",
                details={"rig_id": rig_id, "error": str(e)},
            ) from e

    async def bulk_create(self, tags: list[Tag]) -> list[Tag]:
        """
        Create multiple tags in a single transaction.

        Args:
            tags: List of Tag instances to create

        Returns:
            List of created tags

        Raises:
            DatabaseException: If creation fails
        """
        try:
            self.session.add_all(tags)
            await self.session.flush()
            return tags

        except Exception as e:
            raise DatabaseException(
                "Failed to bulk create tags",
                details={"count": len(tags), "error": str(e)},
            ) from e
