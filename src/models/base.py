"""Base model utilities for reducing duplication in dataclass models."""

from dataclasses import fields
from datetime import datetime
from typing import Any, Dict, Optional, Set


class SerializableDataclass:
    """Mixin providing automatic to_dict serialization for dataclasses.

    Handles common serialization concerns:
    - datetime fields are converted to ISO format strings
    - Additional computed properties can be included via _extra_dict_fields
    """

    _extra_dict_fields: Optional[Set[str]] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert dataclass instance to dictionary representation.

        Serializes all dataclass fields plus any property names listed in
        _extra_dict_fields.
        """
        result = {}
        for f in fields(self):  # type: ignore[arg-type]
            value = getattr(self, f.name)
            if isinstance(value, datetime):
                value = value.isoformat()
            result[f.name] = value

        if self._extra_dict_fields:
            for prop_name in self._extra_dict_fields:
                result[prop_name] = getattr(self, prop_name)

        return result
