"""
Pydantic schemas for Workspace operations.
"""

from typing import Any, Optional

from pydantic import BaseModel, Field

from .common import TimestampMixin


class WorkspaceConfig(BaseModel):
    """Schema for workspace configuration."""

    layout: list[dict[str, Any]] = Field(description="Dashboard layout configuration")
    selected_tags: list[str] = Field(default=[], description="Currently selected tag IDs")
    time_range: Optional[dict[str, str]] = Field(
        default=None, description="Current time range selection"
    )
    theme: str = Field(default="light", description="UI theme (light/dark)")


class WorkspaceCreate(BaseModel):
    """Schema for creating a workspace."""

    name: str = Field(description="Workspace name")
    description: Optional[str] = Field(default=None, description="Workspace description")
    config: WorkspaceConfig = Field(description="Workspace configuration")
    is_public: bool = Field(default=False, description="Whether workspace is public")


class WorkspaceUpdate(BaseModel):
    """Schema for updating a workspace."""

    name: Optional[str] = Field(default=None, description="Workspace name")
    description: Optional[str] = Field(default=None, description="Workspace description")
    config: Optional[WorkspaceConfig] = Field(default=None, description="Workspace configuration")
    is_public: Optional[bool] = Field(default=None, description="Whether workspace is public")


class WorkspaceResponse(TimestampMixin):
    """Schema for workspace responses."""

    id: str = Field(description="Workspace ID")
    name: str = Field(description="Workspace name")
    description: Optional[str] = Field(description="Workspace description")
    user_id: Optional[str] = Field(description="Owner user ID")
    config: WorkspaceConfig = Field(description="Workspace configuration")
    is_public: bool = Field(description="Whether workspace is public")

    class Config:
        from_attributes = True


class WorkspaceListResponse(BaseModel):
    """Schema for workspace list responses."""

    workspaces: list[WorkspaceResponse] = Field(description="List of workspaces")
    total: int = Field(description="Total number of workspaces")
