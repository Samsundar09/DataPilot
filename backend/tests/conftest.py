"""
Pytest configuration and fixtures.

This module provides shared test fixtures for the test suite.
"""

import pytest
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from src.config.database import Base
from src.models.tag import Tag
from src.models.rig import Rig


# Test database URL (in-memory SQLite for tests)
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture
async def test_engine():
    """Create test database engine."""
    engine = create_async_engine(TEST_DATABASE_URL, echo=False)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

    await engine.dispose()


@pytest.fixture
async def test_session(test_engine) -> AsyncSession:
    """Create test database session."""
    async_session_factory = sessionmaker(
        test_engine, class_=AsyncSession, expire_on_commit=False
    )

    async with async_session_factory() as session:
        yield session


@pytest.fixture
async def sample_rig(test_session: AsyncSession) -> Rig:
    """Create a sample rig for testing."""
    rig = Rig(id="rig-001", name="Test Rig 1", location="Test Location", timezone="UTC")
    test_session.add(rig)
    await test_session.commit()
    await test_session.refresh(rig)
    return rig


@pytest.fixture
async def sample_tag(test_session: AsyncSession, sample_rig: Rig) -> Tag:
    """Create a sample tag for testing."""
    tag = Tag(
        id="tag-001",
        name="Test Tag 1",
        description="A test tag",
        unit="PSI",
        data_type="FLOAT",
        rig_id=sample_rig.id,
        category="Pressure",
        sampling_rate=1.0,
    )
    test_session.add(tag)
    await test_session.commit()
    await test_session.refresh(tag)
    return tag
