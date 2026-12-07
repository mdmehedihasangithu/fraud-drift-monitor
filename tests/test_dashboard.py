import math

import pandas as pd
import pytest

from fraud_drift_monitor import dashboard, schema

MONTH = schema.SECONDS_PER_MONTH


def test_alert_false_alarm_rate():
    y = [1, 0, 0, 1, 0]
    alerts = [1, 1, 1, 0, 0]   # 3 alerts: 1 fraud, 2 legitimate
    assert dashboard.alert_false_alarm_rate(y, alerts) == pytest.approx(2 / 3)


def test_alert_false_alarm_rate_without_alerts_is_nan():
    assert math.isnan(dashboard.alert_false_alarm_rate([1, 0], [0, 0]))


def test_monthly_alert_summary():
    df = pd.DataFrame({
        schema.TIME: [0.0, 100.0, 200.0, 2 * MONTH + 1, 2 * MONTH + 2],
        schema.LABEL: [1, 0, 0, 0, 0],
        schema.ALERT: [1, 1, 0, 0, 0],
    })
    out = dashboard.monthly_alert_summary(df)
    assert out.index.tolist() == [0, 2]          # month 1 has no rows
    assert out["n_transactions"].tolist() == [3, 2]
    assert out["n_alerts"].tolist() == [2, 0]
    assert out["n_false_alarms"].tolist() == [1, 0]
    assert out.loc[0, "false_alarm_rate"] == pytest.approx(0.5)
    assert math.isnan(out.loc[2, "false_alarm_rate"])


def _tables():
    drift_table = pd.DataFrame({
        "feature": ["amount", "V1"],
        "psi": [0.31, 0.02],
        "ks_statistic": [0.20, 0.01],
        "ks_p_value": [0.0001, 0.80],
        "drifted": [True, False],
    })
    alert_summary = pd.DataFrame(
        {"n_transactions": [3], "n_alerts": [2], "n_false_alarms": [1],
         "false_alarm_rate": [0.5]},
        index=pd.Index([0], name="month"),
    )
    return drift_table, alert_summary


def test_html_report_contains_tables_and_escapes_title(tmp_path):
    pytest.importorskip("jinja2")
    drift_table, alert_summary = _tables()
    out_path = tmp_path / "report.html"
    html = dashboard.render_html_report(drift_table, alert_summary,
                                        title="Drift & alarms", out_path=out_path)
    assert "<html" in html.lower()
    assert "Drift &amp; alarms" in html
    assert "amount" in html and "V1" in html
    assert out_path.read_text(encoding="utf-8") == html


def test_psi_plot_is_written(tmp_path):
    pytest.importorskip("matplotlib")
    psi_by_window = pd.DataFrame({"amount": [0.01, 0.05, 0.3],
                                  "V1": [0.0, 0.01, 0.02]})
    path = dashboard.plot_psi_over_time(psi_by_window, tmp_path / "psi.png")
    assert path.exists() and path.stat().st_size > 0
