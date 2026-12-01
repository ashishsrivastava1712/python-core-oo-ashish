"""Hospital OPD Queue Manager package.

Exposes the public queue processing routine and result typing for managing
outpatient registrations, emergency insertions, cancellations, and service
order using Python lists.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from hospital_queue.queue_manager import QueueSummary, run_opd_queue

__all__ = ["QueueSummary", "run_opd_queue"]
