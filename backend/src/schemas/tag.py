"""
Pydantic schemas for Tag-related operations.
"""

from typing import Optional

from pydantic import BaseModel, Field

from .common import TimestampMixin


class TagBase(BaseModel):
    """Base schema for Tag with common fields."""

    name: str = Field(description="Tag name")
    description: Optional[str] = Field(default=None, description="Tag description")
    unit: Optional[str] = Field(default=None, description="Unit of measurement")
    data_type: str = Field(description="Data type (FLOAT, INT, BOOLEAN, STRING)")
    category: Optional[str] = Field(default=None, description="Tag category")
    sampling_rate: Optional[float] = Field(default=None, description="Sampling rate in Hz")


class TagCreate(TagBase):
    """Schema for creating a new tag."""

    id: str = Field(description="Unique tag identifier")
    rig_id: str = Field(description="Associated rig ID")


class TagUpdate(BaseModel):
    """Schema for updating a tag."""

    name: Optional[str] = Field(default=None, description="Tag name")
    description: Optional[str] = Field(default=None, description="Tag description")
    unit: Optional[str] = Field(default=None, description="Unit of measurement")
    category: Optional[str] = Field(default=None, description="Tag category")
    sampling_rate: Optional[float] = Field(default=None, description="Sampling rate in Hz")


class TagResponse(TagBase, TimestampMixin):
    """Schema for tag responses."""

    id: str = Field(description="Tag ID")
    rig_id: str = Field(description="Associated rig ID")

    class Config:
        from_attributes = True


class TagSearchRequest(BaseModel):
    """Schema for tag search requests."""

    query: Optional[str] = Field(default=None, description="Search query string")
    rig_id: Optional[str] = Field(default=None, description="Filter by rig ID")
    category: Optional[str] = Field(default=None, description="Filter by category")
    data_type: Optional[str] = Field(default=None, description="Filter by data type")


class TagListResponse(BaseModel):
    """Schema for tag list responses."""

    tags: list[TagResponse] = Field(description="List of tags")
    total: int = Field(description="Total number of tags")
