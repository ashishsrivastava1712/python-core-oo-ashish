"""Multi-Channel Alert Dispatcher package.

Exposes the `notify` function for fanning out operational alert payloads to
multiple recipients with priority levels and arbitrary copied metadata.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from alert_dispatcher.dispatcher import notify

__all__ = ["notify"]
