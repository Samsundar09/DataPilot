"""
Tag API endpoints.

This module defines all API endpoints for tag operations.
"""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status

from src.schemas.tag import (
    TagCreate,
    TagListResponse,
    TagResponse,
    TagSearchRequest,
    TagUpdate,
)
from src.services.tag_service import TagService
from src.api.dependencies import get_tag_service
from src.utils.exceptions import TagNotFoundException, ValidationException

router = APIRouter(prefix="/tags", tags=["tags"])


@router.get("", response_model=TagListResponse)
async def list_tags(
    rig_id: Optional[str] = None,
    category: Optional[str] = None,
    tag_service: TagService = Depends(get_tag_service),
) -> TagListResponse:
    """
    List all tags with optional filters.

    Args:
        rig_id: Filter by rig ID
        category: Filter by category
        tag_service: Injected tag service

    Returns:
        List of tags
    """
    tags = await tag_service.get_all_tags(rig_id=rig_id, category=category)
    return TagListResponse(tags=[TagResponse.model_validate(tag) for tag in tags], total=len(tags))


@router.get("/{tag_id}", response_model=TagResponse)
async def get_tag(
    tag_id: str,
    tag_service: TagService = Depends(get_tag_service),
) -> TagResponse:
    """
    Get a specific tag by ID.

    Args:
        tag_id: Tag identifier
        tag_service: Injected tag service

    Returns:
        Tag details

    Raises:
        HTTPException: If tag not found
    """
    try:
        tag = await tag_service.get_tag_by_id(tag_id)
        return TagResponse.model_validate(tag)
    except TagNotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)


@router.post("/search", response_model=TagListResponse)
async def search_tags(
    request: TagSearchRequest,
    tag_service: TagService = Depends(get_tag_service),
) -> TagListResponse:
    """
    Search tags with filters.

    Args:
        request: Search request parameters
        tag_service: Injected tag service

    Returns:
        List of matching tags
    """
    tags = await tag_service.search_tags(
        query=request.query,
        rig_id=request.rig_id,
        category=request.category,
        data_type=request.data_type,
    )
    return TagListResponse(tags=[TagResponse.model_validate(tag) for tag in tags], total=len(tags))


@router.get("/categories/list", response_model=list[str])
async def get_categories(
    rig_id: Optional[str] = None,
    tag_service: TagService = Depends(get_tag_service),
) -> list[str]:
    """
    Get all unique tag categories.

    Args:
        rig_id: Optional rig ID filter
        tag_service: Injected tag service

    Returns:
        List of category names
    """
    return await tag_service.get_categories(rig_id=rig_id)


@router.post("", response_model=TagResponse, status_code=status.HTTP_201_CREATED)
async def create_tag(
    tag_data: TagCreate,
    tag_service: TagService = Depends(get_tag_service),
) -> TagResponse:
    """
    Create a new tag.

    Args:
        tag_data: Tag creation data
        tag_service: Injected tag service

    Returns:
        Created tag

    Raises:
        HTTPException: If validation fails
    """
    try:
        tag = await tag_service.create_tag(tag_data)
        return TagResponse.model_validate(tag)
    except ValidationException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=e.message)


@router.put("/{tag_id}", response_model=TagResponse)
async def update_tag(
    tag_id: str,
    tag_data: TagUpdate,
    tag_service: TagService = Depends(get_tag_service),
) -> TagResponse:
    """
    Update an existing tag.

    Args:
        tag_id: Tag identifier
        tag_data: Tag update data
        tag_service: Injected tag service

    Returns:
        Updated tag

    Raises:
        HTTPException: If tag not found
    """
    try:
        tag = await tag_service.update_tag(tag_id, tag_data)
        return TagResponse.model_validate(tag)
    except TagNotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)


@router.delete("/{tag_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_tag(
    tag_id: str,
    tag_service: TagService = Depends(get_tag_service),
) -> None:
    """
    Delete a tag.

    Args:
        tag_id: Tag identifier
        tag_service: Injected tag service

    Raises:
        HTTPException: If tag not found
    """
    try:
        await tag_service.delete_tag(tag_id)
    except TagNotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)
