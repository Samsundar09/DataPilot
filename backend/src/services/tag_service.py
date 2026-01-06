"""
Tag service for tag-related business logic.

This service handles all tag operations, coordinating between
the repository layer and API endpoints.
"""

from typing import Optional

from src.models.tag import Tag
from src.repositories.tag_repository import TagRepository
from src.schemas.tag import TagCreate, TagUpdate
from src.utils.exceptions import TagNotFoundException

from .base_service import BaseService


class TagService(BaseService):
    """
    Service for tag operations.

    Handles business logic for tags including CRUD operations,
    search, and validation.
    """

    def __init__(self, tag_repository: TagRepository) -> None:
        """
        Initialize TagService.

        Args:
            tag_repository: Tag repository instance
        """
        self.tag_repository = tag_repository

    async def get_tag_by_id(self, tag_id: str) -> Tag:
        """
        Retrieve a tag by ID.

        Args:
            tag_id: Tag identifier

        Returns:
            Tag instance

        Raises:
            TagNotFoundException: If tag not found
        """
        tag = await self.tag_repository.get_by_id(tag_id)
        if not tag:
            raise TagNotFoundException(f"Tag not found: {tag_id}", details={"tag_id": tag_id})
        return tag

    async def get_all_tags(
        self, rig_id: Optional[str] = None, category: Optional[str] = None
    ) -> list[Tag]:
        """
        Retrieve all tags with optional filters.

        Args:
            rig_id: Filter by rig ID
            category: Filter by category

        Returns:
            List of tags
        """
        filters = {}
        if rig_id:
            filters["rig_id"] = rig_id
        if category:
            filters["category"] = category

        return await self.tag_repository.get_all(filters)

    async def search_tags(
        self,
        query: Optional[str] = None,
        rig_id: Optional[str] = None,
        category: Optional[str] = None,
        data_type: Optional[str] = None,
    ) -> list[Tag]:
        """
        Search tags with filters.

        Args:
            query: Search query string
            rig_id: Filter by rig ID
            category: Filter by category
            data_type: Filter by data type

        Returns:
            List of matching tags
        """
        return await self.tag_repository.search_tags(
            query=query, rig_id=rig_id, category=category, data_type=data_type
        )

    async def create_tag(self, tag_data: TagCreate) -> Tag:
        """
        Create a new tag.

        Args:
            tag_data: Tag creation data

        Returns:
            Created tag instance
        """
        # Check if tag with this ID already exists
        existing_tag = await self.tag_repository.get_by_id(tag_data.id)
        if existing_tag:
            from src.utils.exceptions import ValidationException

            raise ValidationException(
                f"Tag with ID {tag_data.id} already exists", details={"tag_id": tag_data.id}
            )

        tag = Tag(**tag_data.model_dump())
        return await self.tag_repository.create(tag)

    async def update_tag(self, tag_id: str, tag_data: TagUpdate) -> Tag:
        """
        Update an existing tag.

        Args:
            tag_id: Tag identifier
            tag_data: Tag update data

        Returns:
            Updated tag instance

        Raises:
            TagNotFoundException: If tag not found
        """
        # Ensure tag exists
        await self.get_tag_by_id(tag_id)

        # Update only provided fields
        update_data = tag_data.model_dump(exclude_unset=True)
        return await self.tag_repository.update(tag_id, update_data)

    async def delete_tag(self, tag_id: str) -> bool:
        """
        Delete a tag.

        Args:
            tag_id: Tag identifier

        Returns:
            True if deleted successfully

        Raises:
            TagNotFoundException: If tag not found
        """
        return await self.tag_repository.delete(tag_id)

    async def get_tags_by_category(self, rig_id: str, category: str) -> list[Tag]:
        """
        Get all tags for a specific category in a rig.

        Args:
            rig_id: Rig identifier
            category: Tag category

        Returns:
            List of tags
        """
        return await self.tag_repository.get_tags_by_category(rig_id, category)

    async def get_categories(self, rig_id: Optional[str] = None) -> list[str]:
        """
        Get all unique tag categories.

        Args:
            rig_id: Optional rig ID to filter by

        Returns:
            List of category names
        """
        return await self.tag_repository.get_categories(rig_id)

    async def bulk_create_tags(self, tags_data: list[TagCreate]) -> list[Tag]:
        """
        Create multiple tags in a single operation.

        Args:
            tags_data: List of tag creation data

        Returns:
            List of created tags
        """
        tags = [Tag(**tag_data.model_dump()) for tag_data in tags_data]
        return await self.tag_repository.bulk_create(tags)
