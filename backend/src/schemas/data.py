"""
Pydantic schemas for time series data operations.
"""

from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field


class TimeRangeRequest(BaseModel):
    """Schema for time range specification."""

    start_time: datetime = Field(description="Start of time range")
    end_time: datetime = Field(description="End of time range")


class DataQueryRequest(BaseModel):
    """Schema for querying time series data."""

    tag_ids: list[str] = Field(description="List of tag IDs to query")
    start_time: datetime = Field(description="Start of time range")
    end_time: datetime = Field(description="End of time range")
    downsample: Optional[bool] = Field(
        default=True, description="Whether to downsample large datasets"
    )
    target_points: Optional[int] = Field(
        default=1000, description="Target number of points if downsampling"
    )


class TimeSeriesPoint(BaseModel):
    """Schema for a single time series data point."""

    timestamp: datetime = Field(description="Data point timestamp")
    value: float = Field(description="Data point value")
    quality: str = Field(default="GOOD", description="Data quality indicator")


class TagDataResponse(BaseModel):
    """Schema for tag data response."""

    tag_id: str = Field(description="Tag identifier")
    data: list[TimeSeriesPoint] = Field(description="Time series data points")
    count: int = Field(description="Number of data points")
    downsampled: bool = Field(description="Whether data was downsampled")


class DataQueryResponse(BaseModel):
    """Schema for data query response."""

    tags: list[TagDataResponse] = Field(description="Data for each tag")
    query_time_ms: float = Field(description="Query execution time in milliseconds")


class AggregationRequest(BaseModel):
    """Schema for data aggregation request."""

    tag_ids: list[str] = Field(description="List of tag IDs")
    start_time: datetime = Field(description="Start of time range")
    end_time: datetime = Field(description="End of time range")
    interval: str = Field(description="Aggregation interval (e.g., '1min', '1h')")
    agg_function: str = Field(
        default="mean", description="Aggregation function (mean, max, min, median, sum)"
    )


class StatisticsResponse(BaseModel):
    """Schema for statistical data response."""

    tag_id: str = Field(description="Tag identifier")
    count: int = Field(description="Number of data points")
    mean: float = Field(description="Mean value")
    median: float = Field(description="Median value")
    std: float = Field(description="Standard deviation")
    min: float = Field(description="Minimum value")
    max: float = Field(description="Maximum value")
    q25: float = Field(description="25th percentile")
    q75: float = Field(description="75th percentile")
