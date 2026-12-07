import fraud_drift_monitor
from fraud_drift_monitor import schema
from fraud_drift_monitor.drift import KSResult


def test_version_is_set():
    assert fraud_drift_monitor.__version__


def test_schema_has_required_columns():
    assert set(schema.REQUIRED_COLUMNS) == {
        schema.TRANSACTION_ID, schema.TIME, schema.AMOUNT, schema.LABEL
    }


def test_month_is_thirty_days():
    assert schema.SECONDS_PER_MONTH == 30 * 24 * 60 * 60


def test_ks_result_holds_values():
    result = KSResult(statistic=0.5, p_value=0.01)
    assert result.statistic == 0.5
    assert result.p_value == 0.01
