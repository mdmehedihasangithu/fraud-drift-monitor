"""What investigators see, and the HTML monitoring report.

The false-alarm rate investigators experience is the share of *alerts* that
turn out to be legitimate transactions (1 - precision), not the
false-positive rate over all transactions. A model can keep a low
false-positive rate while most of its alerts are wasted reviews, so this
module tracks it month by month next to the drift results.

Milestone: weeks 9-12 (dashboard report, v0.1 release).
"""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

import pandas as pd


def alert_false_alarm_rate(y_true: Sequence[int], alerts: Sequence[int]) -> float:
    """Share of alerts (``alerts == 1``) whose label is legitimate
    (``y_true == 0``): ``FP / (TP + FP)``. Return ``float("nan")`` when there
    are no alerts."""
    raise NotImplementedError("alert_false_alarm_rate")


def monthly_alert_summary(df: pd.DataFrame, time_col: str = "event_time",
                          label_col: str = "is_fraud",
                          alert_col: str = "is_alert") -> pd.DataFrame:
    """Alert counts per 30-day month.

    Month index = ``floor(time / schema.SECONDS_PER_MONTH)``. Return one row
    per month that has transactions, indexed by month (ascending, index name
    ``"month"``), with integer columns ``n_transactions``, ``n_alerts``,
    ``n_false_alarms`` and float column ``false_alarm_rate``
    (``n_false_alarms / n_alerts``, NaN when there are no alerts).
    """
    raise NotImplementedError("monthly_alert_summary")


def plot_psi_over_time(psi_by_window: pd.DataFrame, out_path: str | Path,
                       threshold: float = 0.2) -> Path:
    """Line chart of PSI per feature (columns) over monitoring windows
    (index), with a dashed horizontal line at ``threshold``. Save it to
    ``out_path`` (PNG or SVG) and return the path. Import matplotlib inside
    this function and use the non-interactive "Agg" backend."""
    raise NotImplementedError("plot_psi_over_time")


def render_html_report(drift_table: pd.DataFrame, alert_summary: pd.DataFrame,
                       title: str = "Fraud model drift report",
                       out_path: str | Path | None = None) -> str:
    """Render a self-contained HTML report with jinja2 (import it inside this
    function) and return the HTML string.

    The page must contain: ``title`` (in ``<title>`` and as a heading), the
    drift table (one row per feature, drifted features highlighted), the
    monthly alert summary, the date the report was generated, and a short
    note that the report supports human review and does not by itself prove
    a model is safe or unsafe. Escape all values (jinja2 autoescape). If
    ``out_path`` is given, also write the HTML there as UTF-8.
    """
    raise NotImplementedError("render_html_report")
