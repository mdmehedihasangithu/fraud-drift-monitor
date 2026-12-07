"""Dataset loading, monitoring windows, and the reference/monitoring split.

Drift is measured by comparing a *reference* period (the data the model was
trained and validated on) with later *monitoring* windows. Everything is
ordered by time; nothing is shuffled. Download instructions for each dataset
are in ``data/README.md``; the files themselves are never committed.

Milestone: weeks 1-4 (drift metrics).
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

SOURCES = ("ulb", "paysim", "ieee_cis")


def load_transactions(path: str | Path, source: str) -> pd.DataFrame:
    """Load one public fraud dataset and map it to the canonical schema.

    ``source`` is one of ``SOURCES``. Use the same column mapping as the
    companion tool ``fraud-stream-detector`` (see its ``data.py``):

    - "ulb": ``Time`` -> TIME, ``Amount`` -> AMOUNT, ``Class`` -> LABEL,
      TRANSACTION_ID from the row number; keep ``V1``..``V28``.
    - "paysim": ``step`` (1 step = 1 hour) converted to seconds -> TIME,
      ``amount`` -> AMOUNT, ``isFraud`` -> LABEL; keep ``type`` and the
      balance columns; drop the account-name columns.
    - "ieee_cis": ``TransactionDT`` -> TIME, ``TransactionAmt`` -> AMOUNT,
      ``isFraud`` -> LABEL, ``TransactionID`` -> TRANSACTION_ID.

    Return the frame sorted by TIME. Raise ``ValueError`` for an unknown
    ``source``.
    """
    raise NotImplementedError("load_transactions")


def assign_windows(df: pd.DataFrame, window_seconds: float,
                   time_col: str = "event_time") -> pd.DataFrame:
    """Return a copy of ``df`` with a ``schema.WINDOW`` column added.

    The window index is ``floor((t - t_min) / window_seconds)``, where
    ``t_min`` is the earliest time in ``df``. Windows are fixed length, so a
    window with no transactions simply does not appear. Do not modify the
    input frame.
    """
    raise NotImplementedError("assign_windows")


def reference_split(df: pd.DataFrame, reference_frac: float = 0.3,
                    time_col: str = "event_time") -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split by time into (reference, monitoring).

    The earliest ``reference_frac`` of rows (by ``time_col``) form the
    reference period; the rest are the monitoring period. Every reference
    row must be earlier than every monitoring row. Sort by time; never
    shuffle.
    """
    raise NotImplementedError("reference_split")
