"""Comprehensive tests for InventoryService."""

import pytest

from src.models.product import Product
from src.services.inventory import InventoryService


@pytest.fixture
def service():
    return InventoryService()


@pytest.fixture
def sample_product():
    return Product(name="Widget", price=9.99, category="tools", stock=10)


@pytest.fixture
def stocked_service():
    svc = InventoryService()
    svc.add_product(Product(name="Widget", price=9.99, category="tools", stock=10))
    svc.add_product(
        Product(name="Gadget", price=19.99, category="electronics", stock=3)
    )
    svc.add_product(
        Product(
            name="Doohickey",
            price=4.99,
            category="tools",
            stock=0,
            tags=["clearance"],
        )
    )
    return svc


class TestInventoryBasic:
    def test_empty_inventory(self, service):
        assert service.total_products == 0
        assert service.total_stock_value == 0

    def test_add_product(self, service, sample_product):
        service.add_product(sample_product)
        assert service.total_products == 1

    def test_add_duplicate_raises(self, service, sample_product):
        service.add_product(sample_product)
        with pytest.raises(ValueError, match="already exists"):
            service.add_product(sample_product)

    def test_remove_product(self, service, sample_product):
        service.add_product(sample_product)
        service.remove_product("Widget")
        assert service.total_products == 0

    def test_remove_nonexistent_raises(self, service):
        with pytest.raises(KeyError, match="not found"):
            service.remove_product("Nonexistent")


class TestInventoryGet:
    def test_get_product(self, stocked_service):
        product = stocked_service.get_product("Widget")
        assert product is not None
        assert product.name == "Widget"

    def test_get_nonexistent(self, stocked_service):
        assert stocked_service.get_product("Nonexistent") is None

    def test_list_products(self, stocked_service):
        products = stocked_service.list_products()
        assert len(products) == 3


class TestInventorySearch:
    def test_search_by_category(self, stocked_service):
        tools = stocked_service.search_by_category("tools")
        assert len(tools) == 2

    def test_search_by_category_no_results(self, stocked_service):
        result = stocked_service.search_by_category("furniture")
        assert result == []

    def test_search_by_tag(self, stocked_service):
        clearance = stocked_service.search_by_tag("clearance")
        assert len(clearance) == 1
        assert clearance[0].name == "Doohickey"

    def test_search_by_tag_no_results(self, stocked_service):
        result = stocked_service.search_by_tag("nonexistent")
        assert result == []


class TestInventoryStock:
    def test_get_low_stock(self, stocked_service):
        low = stocked_service.get_low_stock(threshold=5)
        assert len(low) == 2

    def test_get_out_of_stock(self, stocked_service):
        oos = stocked_service.get_out_of_stock()
        assert len(oos) == 1
        assert oos[0].name == "Doohickey"

    def test_restock(self, stocked_service):
        stocked_service.restock("Doohickey", 20)
        product = stocked_service.get_product("Doohickey")
        assert product.stock == 20

    def test_restock_nonexistent_raises(self, stocked_service):
        with pytest.raises(KeyError, match="not found"):
            stocked_service.restock("Nonexistent", 10)

    def test_sell(self, stocked_service):
        total = stocked_service.sell("Widget", 2)
        assert total == 9.99 * 2
        product = stocked_service.get_product("Widget")
        assert product.stock == 8

    def test_sell_nonexistent_raises(self, stocked_service):
        with pytest.raises(KeyError, match="not found"):
            stocked_service.sell("Nonexistent", 1)

    def test_sell_insufficient_stock_raises(self, stocked_service):
        with pytest.raises(ValueError, match="Insufficient stock"):
            stocked_service.sell("Widget", 100)


class TestInventoryProperties:
    def test_total_stock_value(self, stocked_service):
        expected = (9.99 * 10) + (19.99 * 3) + (4.99 * 0)
        assert stocked_service.total_stock_value == expected

    def test_get_categories(self, stocked_service):
        categories = stocked_service.get_categories()
        assert set(categories) == {"tools", "electronics"}


class TestInventoryReport:
    def test_get_inventory_report(self, stocked_service):
        report = stocked_service.get_inventory_report()
        assert report["total_products"] == 3
        assert report["out_of_stock_count"] == 1
        assert report["low_stock_count"] == 2
        assert set(report["categories"]) == {"tools", "electronics"}
        assert report["total_stock_value"] == (9.99 * 10) + (19.99 * 3)
