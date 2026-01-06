"""
Application settings using Pydantic Settings.

This module defines all configuration settings loaded from environment variables.
"""

from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # Application
    app_name: str = Field(default="DataPilot", description="Application name")
    app_version: str = Field(default="0.1.0", description="Application version")
    app_env: str = Field(default="development", description="Application environment")
    debug: bool = Field(default=True, description="Debug mode")

    # Server
    host: str = Field(default="0.0.0.0", description="Server host")
    port: int = Field(default=8000, description="Server port")

    # Database
    database_url: str = Field(
        default="postgresql+asyncpg://datapilot:password@localhost:5432/datapilot",
        description="Database connection URL",
    )
    database_pool_size: int = Field(default=20, description="Database connection pool size")
    database_max_overflow: int = Field(
        default=10, description="Database max overflow connections"
    )

    # Redis Cache
    redis_url: str = Field(default="redis://localhost:6379/0", description="Redis connection URL")
    cache_ttl: int = Field(default=3600, description="Cache TTL in seconds")

    # CORS
    cors_origins: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:5173"],
        description="Allowed CORS origins",
    )
    cors_allow_credentials: bool = Field(default=True, description="Allow credentials in CORS")

    # Security
    secret_key: str = Field(
        default="your-secret-key-here-change-in-production", description="Secret key for JWT"
    )
    algorithm: str = Field(default="HS256", description="JWT algorithm")
    access_token_expire_minutes: int = Field(
        default=30, description="Access token expiration in minutes"
    )

    # Logging
    log_level: str = Field(default="INFO", description="Logging level")
    log_format: str = Field(default="json", description="Log format (json or text)")

    # File Upload
    max_upload_size: int = Field(
        default=104857600, description="Maximum upload size in bytes (default: 100MB)"
    )
    allowed_extensions: List[str] = Field(
        default=[".parquet", ".csv"], description="Allowed file extensions"
    )

    # Data Processing
    default_chunk_size: int = Field(
        default=100000, description="Default chunk size for data processing"
    )
    max_data_points: int = Field(
        default=10000000, description="Maximum number of data points per query"
    )
    downsample_threshold: int = Field(
        default=10000, description="Threshold for auto-downsampling"
    )


# Create a singleton instance
settings = Settings()
