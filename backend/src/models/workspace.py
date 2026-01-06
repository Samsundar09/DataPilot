"""
Workspace model for storing user workspace configurations.
"""

from sqlalchemy import Column, String, Text, JSON

from .base import BaseModel


class Workspace(BaseModel):
    """
    Model representing a user workspace configuration.

    Workspaces store dashboard layouts, selected tags, chart configurations,
    and other user preferences.
    """

    __tablename__ = "workspaces"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    user_id = Column(String, index=True)  # Will be used when auth is implemented
    config = Column(JSON, nullable=False)  # Stores the complete workspace configuration
    is_public = Column(String, default="false")  # 'true' or 'false'

    def __repr__(self) -> str:
        return f"<Workspace(id={self.id}, name={self.name}, user_id={self.user_id})>"
