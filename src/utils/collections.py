"""Collection utilities for managing unique item lists."""

from typing import List, TypeVar

T = TypeVar("T")


class UniqueList:
    """Utility class providing add/remove/contains operations on a unique list.

    Encapsulates the repeated pattern of:
    - Adding an item only if it doesn't already exist
    - Removing an item only if it exists
    - Checking membership
    """

    @staticmethod
    def add(items: List[T], item: T) -> None:
        """Add an item to the list if not already present."""
        if item not in items:
            items.append(item)

    @staticmethod
    def remove(items: List[T], item: T) -> None:
        """Remove an item from the list if present."""
        if item in items:
            items.remove(item)

    @staticmethod
    def contains(items: List[T], item: T) -> bool:
        """Check if an item exists in the list."""
        return item in items
