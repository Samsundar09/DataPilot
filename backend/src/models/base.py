"""
Base model class for all database models.

This module provides the base class with common fields and methods.
"""

from datetime import datetime
from typing import Any

from sqlalchemy import Column, DateTime
from sqlalchemy.ext.declarative import declared_attr

from src.config.database import Base


class BaseModel(Base):
    """
    Abstract base model with common fields.

    All models should inherit from this class to get common
    timestamp fields and utility methods.
    """

    __abstract__ = True

    @declared_attr
    def created_at(cls) -> Column:
        """Timestamp when the record was created."""
        return Column(DateTime, default=datetime.utcnow, nullable=False)

    @declared_attr
    def updated_at(cls) -> Column:
        """Timestamp when the record was last updated."""
        return Column(
            DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
        )

    def to_dict(self) -> dict[str, Any]:
        """
        Convert model instance to dictionary.

        Returns:
            Dictionary representation of the model
        """
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}

    def __repr__(self) -> str:
        """String representation of the model."""
        class_name = self.__class__.__name__
        return f"<{class_name}({self.to_dict()})>"
