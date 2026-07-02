"""Tests for calculator service - good coverage."""

from src.services.calculator import Calculator
import pytest


class TestCalculator:
    def setup_method(self):
        self.calc = Calculator()

    def test_add(self):
        assert self.calc.add(2, 3) == 5

    def test_subtract(self):
        assert self.calc.subtract(5, 3) == 2

    def test_multiply(self):
        assert self.calc.multiply(3, 4) == 12

    def test_divide(self):
        assert self.calc.divide(10, 2) == 5

    def test_divide_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            self.calc.divide(10, 0)

    def test_power(self):
        assert self.calc.power(2, 3) == 8

    def test_square_root(self):
        assert self.calc.square_root(9) == 3

    def test_square_root_negative(self):
        with pytest.raises(ValueError):
            self.calc.square_root(-1)

    def test_percentage(self):
        assert self.calc.percentage(200, 10) == 20

    def test_history(self):
        self.calc.add(1, 2)
        self.calc.subtract(5, 3)
        history = self.calc.get_history()
        assert len(history) == 2

    def test_clear_history(self):
        self.calc.add(1, 2)
        self.calc.clear_history()
        assert len(self.calc.get_history()) == 0
        assert self.calc.last_result == 0

    def test_last_result(self):
        self.calc.add(5, 3)
        assert self.calc.last_result == 8
