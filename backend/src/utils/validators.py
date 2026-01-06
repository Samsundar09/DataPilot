"""
Data validators for DataPilot backend.

This module provides validation functions for various data types and formats.
Each function has a single responsibility: validate one specific aspect.
"""

from datetime import datetime
from typing import Optional

from .exceptions import InvalidTimeRangeException, ValidationException


def validate_time_range(
    start_time: datetime, end_time: datetime, max_days: Optional[int] = None
) -> None:
    """
    Validate that a time range is valid.

    Args:
        start_time: Start of the time range
        end_time: End of the time range
        max_days: Maximum allowed days in range (optional)

    Raises:
        InvalidTimeRangeException: If time range is invalid
    """
    if start_time >= end_time:
        raise InvalidTimeRangeException(
            "Start time must be before end time",
            details={"start_time": start_time, "end_time": end_time},
        )

    if max_days is not None:
        time_diff = end_time - start_time
        if time_diff.days > max_days:
            raise InvalidTimeRangeException(
                f"Time range cannot exceed {max_days} days",
                details={
                    "start_time": start_time,
                    "end_time": end_time,
                    "days": time_diff.days,
                },
            )


def validate_tag_ids(tag_ids: list[str]) -> None:
    """
    Validate a list of tag IDs.

    Args:
        tag_ids: List of tag IDs to validate

    Raises:
        ValidationException: If tag IDs are invalid
    """
    if not tag_ids:
        raise ValidationException("Tag IDs list cannot be empty")

    if len(tag_ids) != len(set(tag_ids)):
        raise ValidationException("Tag IDs must be unique")

    for tag_id in tag_ids:
        if not tag_id or not tag_id.strip():
            raise ValidationException("Tag ID cannot be empty or whitespace")


def validate_file_extension(filename: str, allowed_extensions: list[str]) -> None:
    """
    Validate that a filename has an allowed extension.

    Args:
        filename: Name of the file
        allowed_extensions: List of allowed extensions (e.g., ['.parquet', '.csv'])

    Raises:
        ValidationException: If file extension is not allowed
    """
    if not filename:
        raise ValidationException("Filename cannot be empty")

    file_ext = filename.lower().split(".")[-1] if "." in filename else ""

    normalized_allowed = [ext.lower().lstrip(".") for ext in allowed_extensions]

    if file_ext not in normalized_allowed:
        raise ValidationException(
            f"File extension must be one of: {', '.join(allowed_extensions)}",
            details={"filename": filename, "extension": file_ext},
        )


def validate_chunk_size(chunk_size: int, min_size: int = 1, max_size: int = 1000000) -> None:
    """
    Validate chunk size for data processing.

    Args:
        chunk_size: Chunk size to validate
        min_size: Minimum allowed chunk size
        max_size: Maximum allowed chunk size

    Raises:
        ValidationException: If chunk size is invalid
    """
    if chunk_size < min_size:
        raise ValidationException(
            f"Chunk size must be at least {min_size}",
            details={"chunk_size": chunk_size, "min_size": min_size},
        )

    if chunk_size > max_size:
        raise ValidationException(
            f"Chunk size cannot exceed {max_size}",
            details={"chunk_size": chunk_size, "max_size": max_size},
        )


def validate_target_points(target_points: int, min_points: int = 100) -> None:
    """
    Validate target points for downsampling.

    Args:
        target_points: Number of target points for downsampling
        min_points: Minimum allowed points

    Raises:
        ValidationException: If target points is invalid
    """
    if target_points < min_points:
        raise ValidationException(
            f"Target points must be at least {min_points}",
            details={"target_points": target_points, "min_points": min_points},
        )
