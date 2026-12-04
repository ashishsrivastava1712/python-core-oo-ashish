"""Application Configuration Loader package exports.

Problem:
    Expose the `Config` dataclass at the package level.

Approach:
    Re-export `Config` from `config.models`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from config.models import Config

__all__ = ["Config"]
