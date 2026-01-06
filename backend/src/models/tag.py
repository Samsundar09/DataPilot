"""
Tag model for storing tag metadata.

Tags represent individual time series data sources from drilling rigs.
"""

from sqlalchemy import Column, String, Integer, Float, ForeignKey, Index
from sqlalchemy.orm import relationship

from .base import BaseModel


class Tag(BaseModel):
    """
    Model representing a tag (data point) from a drilling rig.

    A tag is a time series data source with metadata about its type,
    unit, sampling rate, and categorization.
    """

    __tablename__ = "tags"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False, index=True)
    description = Column(String)
    unit = Column(String)
    data_type = Column(
        String, nullable=False
    )  # 'FLOAT', 'INT', 'BOOLEAN', 'STRING'
    rig_id = Column(String, ForeignKey("rigs.id"), nullable=False, index=True)
    category = Column(String, index=True)
    sampling_rate = Column(Float)  # in Hz

    # Relationships
    rig = relationship("Rig", back_populates="tags")

    # Indexes for common queries
    __table_args__ = (
        Index("idx_tag_rig_category", "rig_id", "category"),
        Index("idx_tag_name_search", "name"),
    )

    def __repr__(self) -> str:
        return f"<Tag(id={self.id}, name={self.name}, rig_id={self.rig_id})>"
