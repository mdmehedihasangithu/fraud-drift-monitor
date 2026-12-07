"""Feature drift metrics: Population Stability Index and Kolmogorov-Smirnov.

Both compare the distribution of one feature in a reference period with its
distribution in a later monitoring window.

- PSI is the industry-standard credit/fraud monitoring number. A common rule
  of thumb is PSI < 0.1 "stable", 0.1-0.2 "moderate shift", >= 0.2
  "significant shift". These cut-offs are conventions, not statistical
  tests; record the ones you use in docs/methods.md.
- The two-sample KS test gives a p-value. With hundreds of thousands of
  transactions almost any difference is "significant", so report the KS
  statistic alongside the p-value.

Milestone: weeks 1-4 (drift metrics).
"""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class KSResult:
    """Result of a two-sample Kolmogorov-Smirnov test."""

    statistic: float
    p_value: float


def psi(reference: Sequence[float], current: Sequence[float],
        bins: int | Sequence[float] = 10, eps: float = 1e-4) -> float:
    """Population Stability Index of ``current`` relative to ``reference``.

    Binning:

    - If ``bins`` is an int ``n``, the interior bin edges are
      ``np.quantile(reference, [1/n, 2/n, ..., (n-1)/n])`` (numpy's default
      linear interpolation), with duplicate edges removed, and the outer
      edges are ``-inf`` and ``+inf``.
    - If ``bins`` is a sequence, use it as the full list of edges.
    - Bins are ``[edge_i, edge_{i+1})``: a value equal to an edge belongs to
      the bin above it (``np.searchsorted(edges, x, side="right") - 1``).

    With ``p`` the share of reference values in each bin and ``q`` the share
    of current values, replace any share below ``eps`` with ``eps`` (no
    renormalisation) and return ``sum((q - p) * ln(q / p))``.
    """
    raise NotImplementedError("psi")


def ks_test(reference: Sequence[float], current: Sequence[float]) -> KSResult:
    """Two-sample, two-sided KS test (``scipy.stats.ks_2samp`` with its
    default ``method``). Import scipy inside this function."""
    raise NotImplementedError("ks_test")


def feature_drift_table(reference: pd.DataFrame, current: pd.DataFrame,
                        features: Sequence[str], bins: int = 10,
                        psi_threshold: float = 0.2,
                        alpha: float = 0.01) -> pd.DataFrame:
    """One row per feature, in the order given, with columns
    ``feature``, ``psi``, ``ks_statistic``, ``ks_p_value``, ``drifted``.

    ``drifted`` is True when ``psi >= psi_threshold`` or
    ``ks_p_value < alpha``. Use ``psi`` and ``ks_test`` above.
    """
    raise NotImplementedError("feature_drift_table")
