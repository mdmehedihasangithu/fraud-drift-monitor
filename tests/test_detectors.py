import pytest

from fraud_drift_monitor import detectors, schema
from fraud_drift_monitor.detectors import ErrorRateMonitor

MONTH = schema.SECONDS_PER_MONTH


def test_adwin_stays_quiet_on_a_constant_error_stream():
    pytest.importorskip("river")
    assert detectors.run_error_monitor([0] * 2000) == []


def test_adwin_detects_a_jump_in_error_rate_after_it_happens():
    pytest.importorskip("river")
    alarms = detectors.run_error_monitor([0] * 1000 + [1] * 1000)
    assert alarms, "a jump from 0% to 100% errors must be detected"
    assert 1000 <= alarms[0] < 1200


def test_monitor_counts_updates():
    pytest.importorskip("river")
    monitor = ErrorRateMonitor(delta=0.002)
    for e in [0, 1, 0, 0, 1]:
        assert monitor.update(e) in (True, False)
    assert monitor.n_seen == 5


def test_detection_delay():
    assert detectors.detection_delay([5, 120, 130], drift_start=100) == 20
    assert detectors.detection_delay([5, 100], drift_start=100) == 0


def test_detection_delay_is_none_when_drift_missed():
    assert detectors.detection_delay([5, 50], drift_start=100) is None


def test_count_false_alarms():
    assert detectors.count_false_alarms([5, 99, 120, 130], drift_start=100) == 2
    assert detectors.count_false_alarms([5, 120], drift_start=None) == 2


def test_false_alarms_per_month_uses_drift_free_period_only():
    alarms = [100, 200_000, 1_000_000, 3_000_000]
    # Drift at 1 month: 3 alarms before it, over 1 drift-free month.
    assert detectors.false_alarms_per_month(
        alarms, start_time=0, end_time=2 * MONTH, drift_time=MONTH
    ) == pytest.approx(3.0)
    # No drift: all 4 alarms are false, over 2 months.
    assert detectors.false_alarms_per_month(
        alarms, start_time=0, end_time=2 * MONTH
    ) == pytest.approx(2.0)


def test_recovery_ratio():
    # Lost 0.20 to drift, won back 0.15: 75% recovery.
    assert detectors.recovery_ratio(0.90, 0.70, 0.85) == pytest.approx(0.75)
    assert detectors.recovery_ratio(0.90, 0.70, 0.90) == pytest.approx(1.0)


def test_recovery_ratio_needs_a_loss():
    with pytest.raises(ValueError):
        detectors.recovery_ratio(0.9, 0.9, 0.95)
