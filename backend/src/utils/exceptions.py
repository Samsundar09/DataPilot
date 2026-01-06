"""
Custom exceptions for DataPilot backend.

This module defines all custom exceptions used throughout the application.
Each exception class has a single responsibility and clear purpose.
"""

from typing import Any, Optional


class DataPilotException(Exception):
    """Base exception class for all DataPilot exceptions."""

    def __init__(self, message: str, details: Optional[dict[str, Any]] = None) -> None:
        """
        Initialize the exception.

        Args:
            message: Human-readable error message
            details: Additional error context
        """
        self.message = message
        self.details = details or {}
        super().__init__(self.message)


class DatabaseException(DataPilotException):
    """Raised when database operations fail."""

    pass


class ValidationException(DataPilotException):
    """Raised when data validation fails."""

    pass


class NotFoundException(DataPilotException):
    """Raised when a requested resource is not found."""

    pass


class FileProcessingException(DataPilotException):
    """Raised when file import/export operations fail."""

    pass


class ParquetReadException(FileProcessingException):
    """Raised when reading a Parquet file fails."""

    pass


class ParquetWriteException(FileProcessingException):
    """Raised when writing a Parquet file fails."""

    pass


class DataAggregationException(DataPilotException):
    """Raised when data aggregation or downsampling fails."""

    pass


class CacheException(DataPilotException):
    """Raised when cache operations fail."""

    pass


class AuthenticationException(DataPilotException):
    """Raised when authentication fails."""

    pass


class AuthorizationException(DataPilotException):
    """Raised when user lacks permissions for an operation."""

    pass


class InvalidTimeRangeException(ValidationException):
    """Raised when an invalid time range is provided."""

    pass


class TagNotFoundException(NotFoundException):
    """Raised when a tag is not found."""

    pass


class WorkspaceNotFoundException(NotFoundException):
    """Raised when a workspace is not found."""

    pass


class DataQueryException(DatabaseException):
    """Raised when a data query fails."""

    pass
