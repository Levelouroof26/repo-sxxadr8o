"""Comprehensive tests for Product model."""

import pytest

from src.models.product import Product


class TestProductCreation:
    def test_basic_creation(self):
        product = Product(name="Widget", price=9.99, category="tools")
        assert product.name == "Widget"
        assert product.price == 9.99
        assert product.category == "tools"
        assert product.stock == 0
        assert product.tags == []
        assert product.description is None
        assert product.discount_percent == 0.0

    def test_empty_name_raises(self):
        with pytest.raises(ValueError, match="Product name cannot be empty"):
            Product(name="", price=9.99, category="tools")

    def test_negative_price_raises(self):
        with pytest.raises(ValueError, match="Price cannot be negative"):
            Product(name="Widget", price=-1.0, category="tools")

    def test_negative_stock_raises(self):
        with pytest.raises(ValueError, match="Stock cannot be negative"):
            Product(name="Widget", price=9.99, category="tools", stock=-1)

    def test_invalid_discount_raises(self):
        with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
            Product(name="Widget", price=9.99, category="tools", discount_percent=101)

    def test_full_creation(self):
        product = Product(
            name="Widget",
            price=19.99,
            category="tools",
            stock=100,
            tags=["sale"],
            description="A great widget",
            discount_percent=10,
        )
        assert product.stock == 100
        assert product.tags == ["sale"]
        assert product.description == "A great widget"


class TestProductDiscountedPrice:
    def test_no_discount(self):
        product = Product(name="Widget", price=10.00, category="tools")
        assert product.discounted_price == 10.00

    def test_with_discount(self):
        product = Product(
            name="Widget", price=100.00, category="tools", discount_percent=25
        )
        assert product.discounted_price == 75.00

    def test_full_discount(self):
        product = Product(
            name="Widget", price=50.00, category="tools", discount_percent=100
        )
        assert product.discounted_price == 0.00


class TestProductStock:
    def test_is_in_stock(self):
        product = Product(name="Widget", price=9.99, category="tools", stock=10)
        assert product.is_in_stock is True

    def test_is_not_in_stock(self):
        product = Product(name="Widget", price=9.99, category="tools", stock=0)
        assert product.is_in_stock is False

    def test_add_stock(self):
        product = Product(name="Widget", price=9.99, category="tools", stock=5)
        product.add_stock(10)
        assert product.stock == 15

    def test_add_negative_stock_raises(self):
        product = Product(name="Widget", price=9.99, category="tools", stock=5)
        with pytest.raises(ValueError, match="Cannot add negative stock"):
            product.add_stock(-1)

    def test_remove_stock(self):
        product = Product(name="Widget", price=9.99, category="tools", stock=10)
        product.remove_stock(3)
        assert product.stock == 7

    def test_remove_negative_stock_raises(self):
        product = Product(name="Widget", price=9.99, category="tools", stock=10)
        with pytest.raises(ValueError, match="Cannot remove negative stock"):
            product.remove_stock(-1)

    def test_remove_insufficient_stock_raises(self):
        product = Product(name="Widget", price=9.99, category="tools", stock=5)
        with pytest.raises(ValueError, match="Insufficient stock"):
            product.remove_stock(10)


class TestProductTags:
    def test_add_tag(self):
        product = Product(name="Widget", price=9.99, category="tools")
        product.add_tag("sale")
        assert "sale" in product.tags

    def test_add_duplicate_tag(self):
        product = Product(name="Widget", price=9.99, category="tools")
        product.add_tag("sale")
        product.add_tag("sale")
        assert product.tags.count("sale") == 1

    def test_remove_tag(self):
        product = Product(name="Widget", price=9.99, category="tools", tags=["sale"])
        product.remove_tag("sale")
        assert "sale" not in product.tags

    def test_remove_nonexistent_tag(self):
        product = Product(name="Widget", price=9.99, category="tools")
        product.remove_tag("nonexistent")
        assert product.tags == []


class TestProductDiscount:
    def test_apply_discount(self):
        product = Product(name="Widget", price=100.00, category="tools")
        product.apply_discount(20)
        assert product.discount_percent == 20
        assert product.discounted_price == 80.00

    def test_apply_invalid_discount_raises(self):
        product = Product(name="Widget", price=100.00, category="tools")
        with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
            product.apply_discount(150)


class TestProductToDict:
    def test_to_dict(self):
        product = Product(
            name="Widget",
            price=19.99,
            category="tools",
            stock=10,
            tags=["popular"],
            description="Nice widget",
            discount_percent=10,
        )
        result = product.to_dict()
        assert result["name"] == "Widget"
        assert result["price"] == 19.99
        assert result["category"] == "tools"
        assert result["stock"] == 10
        assert result["tags"] == ["popular"]
        assert result["description"] == "Nice widget"
        assert result["discount_percent"] == 10
        assert result["discounted_price"] == 17.99
