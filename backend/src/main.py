"""
DataPilot FastAPI application.

This is the main entry point for the backend API.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.config.database import init_database, close_database
from src.config.settings import settings
from src.middleware.cors import configure_cors
from src.middleware.error_handler import error_handler_middleware
from src.api.v1 import tags, health


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager.

    Handles startup and shutdown events.
    """
    # Startup
    await init_database()
    yield
    # Shutdown
    await close_database()


# Create FastAPI application
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Next-Generation Drilling Rig Time Series Data Visualization API",
    lifespan=lifespan,
)

# Configure CORS
configure_cors(app)

# Add middleware
app.middleware("http")(error_handler_middleware)

# Include API routers
app.include_router(health.router, prefix="/api/v1")
app.include_router(tags.router, prefix="/api/v1")


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "status": "running",
        "docs_url": "/docs",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level=settings.log_level.lower(),
    )
