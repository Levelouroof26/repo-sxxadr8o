"""User model module."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

from src.models.base import SerializableDataclass
from src.utils.collections import UniqueList


@dataclass
class User(SerializableDataclass):
    """User data model."""

    username: str
    email: str
    created_at: datetime = field(default_factory=datetime.now)
    is_active: bool = True
    roles: List[str] = field(default_factory=list)
    bio: Optional[str] = None

    def __post_init__(self):
        if not self.username:
            raise ValueError("Username cannot be empty")
        if not self.email:
            raise ValueError("Email cannot be empty")

    @property
    def display_name(self) -> str:
        """Get display name (capitalized username)."""
        return self.username.capitalize()

    def add_role(self, role: str) -> None:
        """Add a role to the user."""
        UniqueList.add(self.roles, role)

    def remove_role(self, role: str) -> None:
        """Remove a role from the user."""
        UniqueList.remove(self.roles, role)

    def has_role(self, role: str) -> bool:
        """Check if user has a specific role."""
        return UniqueList.contains(self.roles, role)

    def deactivate(self) -> None:
        """Deactivate user account."""
        self.is_active = False

    def activate(self) -> None:
        """Activate user account."""
        self.is_active = True
