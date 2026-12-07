"""Drift detection on the model's error stream, and how to score a detector.

Feature drift (``drift.py``) says the inputs changed; it does not say the
model got worse. ADWIN (ADaptive WINdowing, Bifet and Gavalda, 2007) watches
a stream of 0/1 errors (1 = the model's decision was wrong, once the label is
known) and signals when the recent error rate differs from the older one.

The scoring helpers below turn a list of alarm positions into the numbers in
the project plan: time to detect injected drift and false drift alarms per
month.

Milestones: weeks 1-4 (``ErrorRateMonitor``) and 5-8 (scoring helpers, used
with the scenarios in ``simulate.py``).
"""
from __future__ import annotations

from collections.abc import Iterable, Sequence


class ErrorRateMonitor:
    """Wraps ``river.drift.ADWIN``.

    Parameters
    ----------
    delta : float
        ADWIN confidence parameter. Smaller values give fewer false alarms
        and slower detection. Record the value used in docs/methods.md.
    """

    def __init__(self, delta: float = 0.002) -> None:
        self.delta = delta
        self.n_seen = 0
        self.detections: list[int] = []
        self.detector_ = None

    def update(self, error: int | bool) -> bool:
        """Feed one 0/1 error. Build the River detector on first use (import
        river inside this method). Increment ``n_seen``. If River reports a
        drift on this update, append the 0-based position of this update to
        ``detections`` and return True; otherwise return False."""
        raise NotImplementedError("ErrorRateMonitor.update")


def run_error_monitor(errors: Iterable[int], delta: float = 0.002) -> list[int]:
    """Run a fresh ``ErrorRateMonitor`` over ``errors`` and return the 0-based
    positions at which drift was signalled."""
    raise NotImplementedError("run_error_monitor")


def detection_delay(alarms: Sequence[float], drift_start: float) -> float | None:
    """Time (or number of events) from ``drift_start`` to the first alarm at or
    after it: ``first_alarm - drift_start``. Return None when no alarm is at
    or after ``drift_start`` (the drift was missed)."""
    raise NotImplementedError("detection_delay")


def count_false_alarms(alarms: Sequence[float], drift_start: float | None) -> int:
    """Number of alarms raised strictly before ``drift_start``. When
    ``drift_start`` is None (a scenario with no injected drift), every alarm
    is false."""
    raise NotImplementedError("count_false_alarms")


def false_alarms_per_month(alarm_times: Sequence[float], start_time: float,
                           end_time: float,
                           drift_time: float | None = None) -> float:
    """False drift alarms per 30-day month (``schema.SECONDS_PER_MONTH``).

    Only the drift-free part of the period counts: from ``start_time`` to
    ``drift_time`` (or to ``end_time`` when ``drift_time`` is None). The
    numerator is the number of alarms in ``[start_time, drift_time)`` (or
    ``[start_time, end_time]``); the denominator is that period's length in
    months.
    """
    raise NotImplementedError("false_alarms_per_month")


def recovery_ratio(before_drift: float, after_drift: float,
                   after_retrain: float) -> float:
    """Share of the accuracy lost to drift that retraining won back:
    ``(after_retrain - after_drift) / (before_drift - after_drift)``.

    1.0 means full recovery, 0.0 means none. Works for any metric where
    higher is better (accuracy, recall at fixed FPR, PR-AUC). Raise
    ``ValueError`` when ``before_drift == after_drift`` (nothing was lost).
    """
    raise NotImplementedError("recovery_ratio")
