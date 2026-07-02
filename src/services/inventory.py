"""Inventory management service."""

from typing import Dict, List, Optional

from src.models.product import Product
from src.services.filters import filter_items


class InventoryService:
    """Service for managing product inventory."""

    def __init__(self):
        self._products: Dict[str, Product] = {}

    @property
    def total_products(self) -> int:
        """Get total number of products."""
        return len(self._products)

    @property
    def total_stock_value(self) -> float:
        """Get total value of all stock."""
        return sum(p.price * p.stock for p in self._products.values())

    def add_product(self, product: Product) -> None:
        """Add a product to inventory."""
        if product.name in self._products:
            raise ValueError(f"Product '{product.name}' already exists")
        self._products[product.name] = product

    def remove_product(self, name: str) -> None:
        """Remove a product from inventory."""
        if name not in self._products:
            raise KeyError(f"Product '{name}' not found")
        del self._products[name]

    def get_product(self, name: str) -> Optional[Product]:
        """Get a product by name."""
        return self._products.get(name)

    def list_products(self) -> List[Product]:
        """List all products."""
        return list(self._products.values())

    def search_by_category(self, category: str) -> List[Product]:
        """Search products by category."""
        return filter_items(self._products, lambda p: p.category == category)

    def search_by_tag(self, tag: str) -> List[Product]:
        """Search products by tag."""
        return filter_items(self._products, lambda p: tag in p.tags)

    def get_low_stock(self, threshold: int = 5) -> List[Product]:
        """Get products with stock below threshold."""
        return filter_items(self._products, lambda p: p.stock < threshold)

    def get_out_of_stock(self) -> List[Product]:
        """Get products that are out of stock."""
        return filter_items(self._products, lambda p: p.stock == 0)

    def restock(self, name: str, quantity: int) -> None:
        """Restock a product."""
        product = self.get_product(name)
        if product is None:
            raise KeyError(f"Product '{name}' not found")
        product.add_stock(quantity)

    def sell(self, name: str, quantity: int) -> float:
        """Sell a product and return total price."""
        product = self.get_product(name)
        if product is None:
            raise KeyError(f"Product '{name}' not found")
        product.remove_stock(quantity)
        return product.discounted_price * quantity

    def get_categories(self) -> List[str]:
        """Get all unique categories."""
        return list(set(p.category for p in self._products.values()))

    def get_inventory_report(self) -> dict:
        """Generate inventory report."""
        return {
            "total_products": self.total_products,
            "total_stock_value": self.total_stock_value,
            "out_of_stock_count": len(self.get_out_of_stock()),
            "low_stock_count": len(self.get_low_stock()),
            "categories": self.get_categories(),
        }
