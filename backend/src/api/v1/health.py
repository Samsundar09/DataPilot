"""
Health check endpoint.
"""

from datetime import datetime

from fastapi import APIRouter

from src.config.settings import settings
from src.schemas.common import HealthCheckResponse

router = APIRouter(prefix="/health", tags=["health"])


@router.get("", response_model=HealthCheckResponse)
async def health_check() -> HealthCheckResponse:
    """
    Health check endpoint.

    Returns:
        Health status and basic info
    """
    return HealthCheckResponse(
        status="healthy",
        version=settings.app_version,
        timestamp=datetime.utcnow(),
    )
