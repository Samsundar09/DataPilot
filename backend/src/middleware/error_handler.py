"""
Global error handling middleware.

This module provides centralized error handling for the application.
"""

from fastapi import Request, status
from fastapi.responses import JSONResponse

from src.utils.exceptions import (
    DataPilotException,
    NotFoundException,
    ValidationException,
    AuthenticationException,
    AuthorizationException,
)


async def error_handler_middleware(request: Request, call_next):
    """
    Middleware to handle errors globally.

    Args:
        request: FastAPI request
        call_next: Next middleware/endpoint

    Returns:
        Response or error response
    """
    try:
        return await call_next(request)
    except DataPilotException as e:
        return handle_datapilot_exception(e)
    except Exception as e:
        return handle_unexpected_exception(e)


def handle_datapilot_exception(exc: DataPilotException) -> JSONResponse:
    """
    Handle custom DataPilot exceptions.

    Args:
        exc: DataPilot exception

    Returns:
        JSON error response
    """
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR

    if isinstance(exc, NotFoundException):
        status_code = status.HTTP_404_NOT_FOUND
    elif isinstance(exc, ValidationException):
        status_code = status.HTTP_400_BAD_REQUEST
    elif isinstance(exc, AuthenticationException):
        status_code = status.HTTP_401_UNAUTHORIZED
    elif isinstance(exc, AuthorizationException):
        status_code = status.HTTP_403_FORBIDDEN

    return JSONResponse(
        status_code=status_code,
        content={"error": exc.__class__.__name__, "message": exc.message, "details": exc.details},
    )


def handle_unexpected_exception(exc: Exception) -> JSONResponse:
    """
    Handle unexpected exceptions.

    Args:
        exc: Unexpected exception

    Returns:
        JSON error response
    """
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "InternalServerError",
            "message": "An unexpected error occurred",
            "details": {"type": exc.__class__.__name__, "message": str(exc)},
        },
    )
