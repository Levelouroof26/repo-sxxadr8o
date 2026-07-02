"""Decorator for recording operations with history tracking."""

import functools
from typing import Callable


def recorded_operation(format_str: str) -> Callable:
    """Decorator that records calculator operations to history.

    Args:
        format_str: A format string describing the operation.
            Use {a}, {b}, {n}, {base}, {exponent}, {value}, {percent}
            as placeholders for arguments, and {result} for the return value.
    """

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(self, *args, **kwargs):
            result = func(self, *args, **kwargs)

            # Build format context from function signature
            import inspect

            sig = inspect.signature(func)
            params = list(sig.parameters.keys())[1:]  # skip 'self'
            format_kwargs = {}
            for i, param_name in enumerate(params):
                if i < len(args):
                    format_kwargs[param_name] = args[i]
                elif param_name in kwargs:
                    format_kwargs[param_name] = kwargs[param_name]
            format_kwargs["result"] = result

            operation = format_str.format(**format_kwargs)
            self._record(operation)
            return result

        return wrapper

    return decorator
