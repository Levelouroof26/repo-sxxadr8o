"""Calculator service module."""

from typing import List


class Calculator:
    """A calculator service with history tracking."""

    def __init__(self):
        self.history: List[str] = []
        self._last_result: float = 0

    @property
    def last_result(self) -> float:
        """Get the last calculation result."""
        return self._last_result

    def add(self, a: float, b: float) -> float:
        """Add two numbers."""
        result = a + b
        self._record(f"{a} + {b} = {result}")
        return result

    def subtract(self, a: float, b: float) -> float:
        """Subtract b from a."""
        result = a - b
        self._record(f"{a} - {b} = {result}")
        return result

    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers."""
        result = a * b
        self._record(f"{a} * {b} = {result}")
        return result

    def divide(self, a: float, b: float) -> float:
        """Divide a by b."""
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        result = a / b
        self._record(f"{a} / {b} = {result}")
        return result

    def power(self, base: float, exponent: float) -> float:
        """Raise base to the power of exponent."""
        result = base**exponent
        self._record(f"{base} ^ {exponent} = {result}")
        return result

    def square_root(self, n: float) -> float:
        """Calculate square root."""
        if n < 0:
            raise ValueError("Cannot calculate square root of negative number")
        result = n**0.5
        self._record(f"sqrt({n}) = {result}")
        return result

    def percentage(self, value: float, percent: float) -> float:
        """Calculate percentage of a value."""
        result = value * percent / 100
        self._record(f"{percent}% of {value} = {result}")
        return result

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
