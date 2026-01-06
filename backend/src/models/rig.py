"""
Rig model for storing drilling rig information.
"""

from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from .base import BaseModel


class Rig(BaseModel):
    """
    Model representing a drilling rig.

    Each rig can have multiple tags associated with it.
    """

    __tablename__ = "rigs"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False, index=True, unique=True)
    location = Column(String)
    timezone = Column(String, default="UTC")

    # Relationships
    tags = relationship("Tag", back_populates="rig", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Rig(id={self.id}, name={self.name}, location={self.location})>"
