"""Product model module."""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Product:
    """Product data model."""

    name: str
    price: float
    category: str
    stock: int = 0
    tags: List[str] = field(default_factory=list)
    description: Optional[str] = None
    discount_percent: float = 0.0

    def __post_init__(self):
        if not self.name:
            raise ValueError("Product name cannot be empty")
        if self.price < 0:
            raise ValueError("Price cannot be negative")
        if self.stock < 0:
            raise ValueError("Stock cannot be negative")
        if not 0 <= self.discount_percent <= 100:
            raise ValueError("Discount must be between 0 and 100")

    @property
    def discounted_price(self) -> float:
        """Calculate price after discount."""
        return round(self.price * (1 - self.discount_percent / 100), 2)

    @property
    def is_in_stock(self) -> bool:
        """Check if product is in stock."""
        return self.stock > 0

    def add_stock(self, quantity: int) -> None:
        """Add stock quantity."""
        if quantity < 0:
            raise ValueError("Cannot add negative stock")
        self.stock += quantity

    def remove_stock(self, quantity: int) -> None:
        """Remove stock quantity."""
        if quantity < 0:
            raise ValueError("Cannot remove negative stock")
        if quantity > self.stock:
            raise ValueError("Insufficient stock")
        self.stock -= quantity

    def add_tag(self, tag: str) -> None:
        """Add a tag to the product."""
        if tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag: str) -> None:
        """Remove a tag from the product."""
        if tag in self.tags:
            self.tags.remove(tag)

    def apply_discount(self, percent: float) -> None:
        """Apply a discount percentage."""
        if not 0 <= percent <= 100:
            raise ValueError("Discount must be between 0 and 100")
        self.discount_percent = percent

    def to_dict(self) -> dict:
        """Convert product to dictionary representation."""
        return {
            "name": self.name,
            "price": self.price,
            "category": self.category,
            "stock": self.stock,
            "tags": self.tags,
            "description": self.description,
            "discount_percent": self.discount_percent,
            "discounted_price": self.discounted_price,
        }
