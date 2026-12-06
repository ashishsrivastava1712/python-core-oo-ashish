"""Problem 11.5: Order Fulfillment Saga Runner — Saga Engine (Hard).

Problem:
    An order-fulfillment workflow runs a sequence of distributed steps
    (reserve stock -> charge card -> create shipment). When any step fails,
    every previously completed step must run its compensating action in
    reverse order (LIFO). If one compensation fails, the error must be logged
    without stopping the remaining compensations.

Approach:
    1. Define `@dataclass(frozen=True) class SagaStep` holding an `action`
       callable and its matching `compensate` callable.
    2. Implement `run_saga(steps)` to execute each step in order and record
       `'<action_name>:ok'` on success.
    3. If a step raises an exception, record `'<action_name>:FAILED'`, stop
       forward execution, and iterate `reversed(completed)` to run every
       compensation inside its own `try / except` so compensation failures are
       logged and never block earlier steps from rolling back.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
import logging

# Logger used to record unexpected failures inside compensation handlers.
logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class SagaStep:
    """One forward action paired with its rollback compensation action."""

    action: Callable[[], None]
    compensate: Callable[[], None]
    name: str | None = None
    compensate_name: str | None = None

    @property
    def action_label(self) -> str:
        """Return display name for the forward action."""
        return self.name or self.action.__name__

    @property
    def compensate_label(self) -> str:
        """Return display name for the compensating action."""
        return self.compensate_name or self.compensate.__name__


def run_saga(steps: list[SagaStep]) -> list[str]:
    """Execute saga steps in order and compensate in reverse on failure.

    Args:
        steps: Ordered list of `SagaStep` instances forming the workflow.

    Returns:
        Execution trace list such as
        `['reserve_stock:ok', 'charge_card:ok', 'create_shipment:FAILED',
        'refund:ok', 'release_stock:ok']`.
    """
    log: list[str] = []
    completed: list[SagaStep] = []

    for step in steps:
        try:
            step.action()
        except Exception as err:
            # Record the failing step and roll back all previously completed steps.
            logger.error("Step '%s' failed: %s", step.action_label, err)
            log.append(f"{step.action_label}:FAILED")

            # Run compensations in reverse completion order (LIFO).
            for done_step in reversed(completed):
                try:
                    done_step.compensate()
                except Exception as comp_err:
                    # Log compensation failure and keep rolling back remaining steps.
                    logger.error(
                        "Compensation '%s' failed: %s",
                        done_step.compensate_label,
                        comp_err,
                    )
                    log.append(f"{done_step.compensate_label}:FAILED")
                else:
                    log.append(f"{done_step.compensate_label}:ok")
            break
        else:
            # Mark step completed only after its action succeeds.
            completed.append(step)
            log.append(f"{step.action_label}:ok")

    return log
