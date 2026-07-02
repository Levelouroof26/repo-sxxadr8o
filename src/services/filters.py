"""Filtering utilities for collection-based services."""

from typing import Callable, Dict, List, TypeVar

T = TypeVar("T")


def filter_items(items: Dict[str, T], predicate: Callable[[T], bool]) -> List[T]:
    """Filter dictionary values by a predicate function.

    Extracts the common pattern of:
        [item for item in collection.values() if predicate(item)]

    Args:
        items: Dictionary of items to filter.
        predicate: Function that returns True for items to include.

    Returns:
        List of items matching the predicate.
    """
    return [item for item in items.values() if predicate(item)]
