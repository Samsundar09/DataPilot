"""
Base service class for business logic.

Services encapsulate business logic and coordinate between repositories.
They should not contain database access code directly.
"""

from abc import ABC


class BaseService(ABC):
    """
    Abstract base class for service layer.

    Services handle business logic and use repositories for data access.
    Each service should have a single, well-defined responsibility.
    """

    pass
