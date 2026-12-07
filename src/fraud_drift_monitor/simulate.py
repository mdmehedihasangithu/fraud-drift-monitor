"""Simulated drift scenarios with a known start time.

Real drift has no ground truth: nobody records the moment fraud patterns
changed. To measure time-to-detect and false alarms, inject drift of a known
kind at a known time into a time-ordered public dataset, then run the
monitors. Every function returns a modified **copy**; the input frame is
never changed.

Scenarios in the project plan:

- a new merchant type (a category value that did not exist before),
- a seasonal spike (amounts scaled up for a period, for example holidays),
- a gradual or sudden shift in a numeric feature,
- a change in the model's error rate (for ADWIN).

Milestone: weeks 5-8 (drift simulations).
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def inject_mean_shift(df: pd.DataFrame, column: str, start_time: float,
                      shift: float, time_col: str = "event_time") -> pd.DataFrame:
    """Add ``shift`` to ``column`` for every row with ``time_col >= start_time``
    (a sudden shift). Rows before ``start_time`` are unchanged."""
    raise NotImplementedError("inject_mean_shift")


def inject_seasonal_spike(df: pd.DataFrame, start_time: float, end_time: float,
                          amount_factor: float, time_col: str = "event_time",
                          amount_col: str = "amount") -> pd.DataFrame:
    """Multiply ``amount_col`` by ``amount_factor`` for rows with
    ``start_time <= time_col < end_time``. Rows outside the period are
    unchanged."""
    raise NotImplementedError("inject_seasonal_spike")


def inject_new_category(df: pd.DataFrame, column: str, new_value: object,
                        start_time: float, frac: float, seed: int = 0,
                        time_col: str = "event_time") -> pd.DataFrame:
    """Simulate a new merchant type appearing at ``start_time``.

    Among the rows with ``time_col >= start_time`` (``n_after`` rows), choose
    exactly ``round(frac * n_after)`` rows without replacement using
    ``np.random.default_rng(seed)`` and set ``column`` to ``new_value``.
    Rows before ``start_time`` are unchanged. The same seed must give the
    same rows.
    """
    raise NotImplementedError("inject_new_category")


def simulate_error_stream(n_before: int, n_after: int, p_before: float,
                          p_after: float, seed: int = 0) -> np.ndarray:
    """A 0/1 integer array of length ``n_before + n_after``: each of the first
    ``n_before`` entries is 1 with probability ``p_before``, each of the rest
    is 1 with probability ``p_after``. Use ``np.random.default_rng(seed)``
    and set an entry to 1 when ``rng.uniform() < p``. The drift starts at
    position ``n_before``."""
    raise NotImplementedError("simulate_error_stream")
