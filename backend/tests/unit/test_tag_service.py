"""
Unit tests for TagService.

This module demonstrates proper unit testing with pytest.
"""

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.tag import Tag
from src.models.rig import Rig
from src.repositories.tag_repository import TagRepository
from src.services.tag_service import TagService
from src.schemas.tag import TagCreate, TagUpdate
from src.utils.exceptions import TagNotFoundException, ValidationException


@pytest.fixture
def tag_service(test_session: AsyncSession) -> TagService:
    """Create TagService instance for testing."""
    tag_repository = TagRepository(test_session)
    return TagService(tag_repository)


class TestTagService:
    """Test cases for TagService."""

    @pytest.mark.asyncio
    async def test_get_tag_by_id_success(
        self, tag_service: TagService, sample_tag: Tag
    ) -> None:
        """Test retrieving a tag by ID successfully."""
        tag = await tag_service.get_tag_by_id(sample_tag.id)

        assert tag is not None
        assert tag.id == sample_tag.id
        assert tag.name == sample_tag.name

    @pytest.mark.asyncio
    async def test_get_tag_by_id_not_found(self, tag_service: TagService) -> None:
        """Test retrieving a non-existent tag raises exception."""
        with pytest.raises(TagNotFoundException) as exc_info:
            await tag_service.get_tag_by_id("non-existent-id")

        assert "not found" in exc_info.value.message.lower()

    @pytest.mark.asyncio
    async def test_get_all_tags(
        self, tag_service: TagService, sample_tag: Tag
    ) -> None:
        """Test retrieving all tags."""
        tags = await tag_service.get_all_tags()

        assert len(tags) >= 1
        assert any(tag.id == sample_tag.id for tag in tags)

    @pytest.mark.asyncio
    async def test_get_all_tags_with_filters(
        self, tag_service: TagService, sample_tag: Tag
    ) -> None:
        """Test retrieving tags with filters."""
        tags = await tag_service.get_all_tags(rig_id=sample_tag.rig_id)

        assert len(tags) >= 1
        assert all(tag.rig_id == sample_tag.rig_id for tag in tags)

    @pytest.mark.asyncio
    async def test_search_tags_by_name(
        self, tag_service: TagService, sample_tag: Tag
    ) -> None:
        """Test searching tags by name."""
        tags = await tag_service.search_tags(query="Test")

        assert len(tags) >= 1
        assert any(tag.id == sample_tag.id for tag in tags)

    @pytest.mark.asyncio
    async def test_create_tag_success(
        self, tag_service: TagService, sample_rig: Rig
    ) -> None:
        """Test creating a tag successfully."""
        tag_data = TagCreate(
            id="tag-new",
            name="New Tag",
            description="A new tag",
            unit="RPM",
            data_type="FLOAT",
            rig_id=sample_rig.id,
            category="Rotation",
            sampling_rate=10.0,
        )

        tag = await tag_service.create_tag(tag_data)

        assert tag.id == "tag-new"
        assert tag.name == "New Tag"
        assert tag.unit == "RPM"

    @pytest.mark.asyncio
    async def test_create_tag_duplicate_id(
        self, tag_service: TagService, sample_tag: Tag
    ) -> None:
        """Test creating a tag with duplicate ID raises exception."""
        tag_data = TagCreate(
            id=sample_tag.id,  # Duplicate ID
            name="Duplicate Tag",
            unit="PSI",
            data_type="FLOAT",
            rig_id=sample_tag.rig_id,
        )

        with pytest.raises(ValidationException) as exc_info:
            await tag_service.create_tag(tag_data)

        assert "already exists" in exc_info.value.message.lower()

    @pytest.mark.asyncio
    async def test_update_tag_success(
        self, tag_service: TagService, sample_tag: Tag
    ) -> None:
        """Test updating a tag successfully."""
        tag_data = TagUpdate(name="Updated Name", description="Updated description")

        updated_tag = await tag_service.update_tag(sample_tag.id, tag_data)

        assert updated_tag.id == sample_tag.id
        assert updated_tag.name == "Updated Name"
        assert updated_tag.description == "Updated description"

    @pytest.mark.asyncio
    async def test_update_tag_not_found(self, tag_service: TagService) -> None:
        """Test updating a non-existent tag raises exception."""
        tag_data = TagUpdate(name="Updated Name")

        with pytest.raises(TagNotFoundException):
            await tag_service.update_tag("non-existent-id", tag_data)

    @pytest.mark.asyncio
    async def test_delete_tag_success(
        self, tag_service: TagService, sample_tag: Tag
    ) -> None:
        """Test deleting a tag successfully."""
        result = await tag_service.delete_tag(sample_tag.id)

        assert result is True

        # Verify tag is deleted
        with pytest.raises(TagNotFoundException):
            await tag_service.get_tag_by_id(sample_tag.id)

    @pytest.mark.asyncio
    async def test_delete_tag_not_found(self, tag_service: TagService) -> None:
        """Test deleting a non-existent tag raises exception."""
        with pytest.raises(TagNotFoundException):
            await tag_service.delete_tag("non-existent-id")

    @pytest.mark.asyncio
    async def test_get_categories(
        self, tag_service: TagService, sample_tag: Tag
    ) -> None:
        """Test getting all tag categories."""
        categories = await tag_service.get_categories()

        assert len(categories) >= 1
        assert sample_tag.category in categories
