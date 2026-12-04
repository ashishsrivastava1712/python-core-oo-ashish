"""Problem 10.4: Application Configuration Loader — Config Dataclass (Medium).

Problem:
    An application loads settings from a JSON/dict payload where optional
    keys may be omitted and legacy/unknown keys may still be present. The
    loader should fill in safe defaults, warn about unknown keys instead of
    crashing, serialize cleanly to JSON, and support non-destructive copies
    via `dataclasses.replace`.

Approach:
    1. Define `@dataclass class Config` with defaults (`host='localhost'`,
       `port=8080`, `debug=False`, `tags=field(default_factory=list)`).
    2. Implement `from_dict(data)` using `dataclasses.fields(cls)` to split
       known fields from unknown keys and log a `WARNING` for unknown keys.
    3. Implement `to_json()` using `dataclasses.asdict(self)` and `json.dumps`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field, fields
import json
import logging
from typing import Any

# Module logger used to report ignored unknown configuration keys.
logger = logging.getLogger(__name__)


@dataclass
class Config:
    """Application runtime configuration with sensible defaults."""

    host: str = "localhost"
    port: int = 8080
    debug: bool = False
    tags: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Config:
        """Build a `Config` from a dictionary, ignoring unknown keys.

        Args:
            data: Raw configuration dictionary (e.g., parsed from JSON/env).

        Returns:
            A `Config` instance populated with known keys and defaults.
        """
        # Discover valid field names dynamically from the dataclass metadata.
        valid_keys = {f.name for f in fields(cls)}

        # Identify and warn about any unrecognized keys without raising.
        unknown_keys = sorted(key for key in data if key not in valid_keys)
        if unknown_keys:
            logger.warning(
                "ignoring unknown config keys: %s",
                ", ".join(unknown_keys),
            )

        # Keep only valid fields and make a shallow copy of tags if provided.
        known_data = {
            key: value for key, value in data.items() if key in valid_keys
        }
        if "tags" in known_data and isinstance(known_data["tags"], list):
            known_data["tags"] = list(known_data["tags"])

        return cls(**known_data)

    def to_json(self) -> str:
        """Serialize this configuration object into a JSON string.

        Returns:
            JSON representation produced via `dataclasses.asdict(self)`.
        """
        return json.dumps(asdict(self))
