"""
Time series data model.

This model stores actual time series data points from drilling rigs.
For TimescaleDB, this table will be converted to a hypertable.
"""

from sqlalchemy import Column, String, DateTime, Float, Integer, Index

from .base import BaseModel


class TimeSeriesData(BaseModel):
    """
    Model representing a single time series data point.

    This table will be converted to a TimescaleDB hypertable partitioned
    by timestamp for optimal time-series query performance.
    """

    __tablename__ = "time_series_data"

    id = Column(Integer, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime, nullable=False, index=True)
    tag_id = Column(String, nullable=False, index=True)
    value = Column(Float, nullable=False)
    quality = Column(String, default="GOOD")  # 'GOOD', 'BAD', 'UNCERTAIN'

    # Composite index for common time-range queries
    __table_args__ = (
        Index("idx_timeseries_tag_timestamp", "tag_id", "timestamp"),
        Index("idx_timeseries_timestamp", "timestamp"),
    )

    def __repr__(self) -> str:
        return (
            f"<TimeSeriesData(tag_id={self.tag_id}, "
            f"timestamp={self.timestamp}, value={self.value})>"
        )
