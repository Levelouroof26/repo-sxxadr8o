"""Calculator service module."""

from typing import List

from src.services.operation_recorder import recorded_operation


class Calculator:
    """A calculator service with history tracking."""

    def __init__(self):
        self.history: List[str] = []
        self._last_result: float = 0

    @property
    def last_result(self) -> float:
        """Get the last calculation result."""
        return self._last_result

    @recorded_operation("{a} + {b} = {result}")
    def add(self, a: float, b: float) -> float:
        """Add two numbers."""
        return a + b

    @recorded_operation("{a} - {b} = {result}")
    def subtract(self, a: float, b: float) -> float:
        """Subtract b from a."""
        return a - b

    @recorded_operation("{a} * {b} = {result}")
    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers."""
        return a * b

    @recorded_operation("{a} / {b} = {result}")
    def divide(self, a: float, b: float) -> float:
        """Divide a by b."""
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    @recorded_operation("{base} ^ {exponent} = {result}")
    def power(self, base: float, exponent: float) -> float:
        """Raise base to the power of exponent."""
        return base**exponent

    @recorded_operation("sqrt({n}) = {result}")
    def square_root(self, n: float) -> float:
        """Calculate square root."""
        if n < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return n**0.5

    @recorded_operation("{percent}% of {value} = {result}")
    def percentage(self, value: float, percent: float) -> float:
        """Calculate percentage of a value."""
        return value * percent / 100

    def clear_history(self) -> None:
        """Clear calculation history."""
        self.history.clear()
        self._last_result = 0

    def get_history(self) -> List[str]:
        """Get calculation history."""
        return self.history.copy()

    def _record(self, operation: str) -> None:
        """Record an operation in history."""
        self.history.append(operation)
        result_str = operation.split("= ")[-1]
        self._last_result = float(result_str)
