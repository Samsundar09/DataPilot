"""
CORS configuration middleware.
"""

from fastapi.middleware.cors import CORSMiddleware

from src.config.settings import settings


def configure_cors(app):
    """
    Configure CORS middleware for the application.

    Args:
        app: FastAPI application instance
    """
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=settings.cors_allow_credentials,
        allow_methods=["*"],
        allow_headers=["*"],
    )
