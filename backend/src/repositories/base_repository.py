"""
Base repository class providing generic database operations.

This module implements the Repository pattern to separate data access logic
from business logic. All repositories should inherit from BaseRepository.
"""

from abc import ABC, abstractmethod
from typing import Any, Generic, Optional, Type, TypeVar

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.config.database import Base
from src.utils.exceptions import DatabaseException, NotFoundException

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(ABC, Generic[ModelType]):
    """
    Abstract base repository class.

    Provides common CRUD operations for database models.
    Each repository should handle a single model type.
    """

    def __init__(self, model: Type[ModelType], session: AsyncSession) -> None:
        """
        Initialize the repository.

        Args:
            model: SQLAlchemy model class
            session: Database session
        """
        self.model = model
        self.session = session

    async def get_by_id(self, id: str) -> Optional[ModelType]:
        """
        Retrieve a single record by ID.

        Args:
            id: Record identifier

        Returns:
            Model instance or None if not found

        Raises:
            DatabaseException: If query fails
        """
        try:
            result = await self.session.execute(select(self.model).where(self.model.id == id))
            return result.scalar_one_or_none()
        except Exception as e:
            raise DatabaseException(
                f"Failed to retrieve {self.model.__name__} by ID",
                details={"id": id, "error": str(e)},
            ) from e

    async def get_all(self, filters: Optional[dict[str, Any]] = None) -> list[ModelType]:
        """
        Retrieve all records matching the given filters.

        Args:
            filters: Dictionary of field:value pairs for filtering

        Returns:
            List of model instances

        Raises:
            DatabaseException: If query fails
        """
        try:
            query = select(self.model)

            if filters:
                for field, value in filters.items():
                    if hasattr(self.model, field):
                        query = query.where(getattr(self.model, field) == value)

            result = await self.session.execute(query)
            return list(result.scalars().all())
        except Exception as e:
            raise DatabaseException(
                f"Failed to retrieve {self.model.__name__} records",
                details={"filters": filters, "error": str(e)},
            ) from e

    async def create(self, entity: ModelType) -> ModelType:
        """
        Create a new record.

        Args:
            entity: Model instance to create

        Returns:
            Created model instance

        Raises:
            DatabaseException: If creation fails
        """
        try:
            self.session.add(entity)
            await self.session.flush()
            await self.session.refresh(entity)
            return entity
        except Exception as e:
            raise DatabaseException(
                f"Failed to create {self.model.__name__}",
                details={"error": str(e)},
            ) from e

    async def update(self, id: str, data: dict[str, Any]) -> ModelType:
        """
        Update an existing record.

        Args:
            id: Record identifier
            data: Dictionary of fields to update

        Returns:
            Updated model instance

        Raises:
            NotFoundException: If record not found
            DatabaseException: If update fails
        """
        try:
            entity = await self.get_by_id(id)
            if not entity:
                raise NotFoundException(
                    f"{self.model.__name__} not found", details={"id": id}
                )

            for field, value in data.items():
                if hasattr(entity, field) and value is not None:
                    setattr(entity, field, value)

            await self.session.flush()
            await self.session.refresh(entity)
            return entity
        except NotFoundException:
            raise
        except Exception as e:
            raise DatabaseException(
                f"Failed to update {self.model.__name__}",
                details={"id": id, "error": str(e)},
            ) from e

    async def delete(self, id: str) -> bool:
        """
        Delete a record.

        Args:
            id: Record identifier

        Returns:
            True if deleted successfully

        Raises:
            NotFoundException: If record not found
            DatabaseException: If deletion fails
        """
        try:
            entity = await self.get_by_id(id)
            if not entity:
                raise NotFoundException(
                    f"{self.model.__name__} not found", details={"id": id}
                )

            await self.session.delete(entity)
            await self.session.flush()
            return True
        except NotFoundException:
            raise
        except Exception as e:
            raise DatabaseException(
                f"Failed to delete {self.model.__name__}",
                details={"id": id, "error": str(e)},
            ) from e

    async def exists(self, id: str) -> bool:
        """
        Check if a record exists.

        Args:
            id: Record identifier

        Returns:
            True if record exists

        Raises:
            DatabaseException: If query fails
        """
        try:
            result = await self.session.execute(select(self.model).where(self.model.id == id))
            return result.scalar_one_or_none() is not None
        except Exception as e:
            raise DatabaseException(
                f"Failed to check {self.model.__name__} existence",
                details={"id": id, "error": str(e)},
            ) from e
