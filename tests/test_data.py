import numpy as np
import pandas as pd
import pytest

from fraud_drift_monitor import data, schema


def _toy_ulb(tmp_path):
    rng = np.random.default_rng(0)
    n = 50
    frame = pd.DataFrame({"Time": np.sort(rng.uniform(0, 1000, n))})
    for i in range(1, 29):
        frame[f"V{i}"] = rng.normal(size=n)
    frame["Amount"] = rng.uniform(1, 500, n).round(2)
    frame["Class"] = (rng.uniform(size=n) < 0.1).astype(int)
    path = tmp_path / "creditcard.csv"
    frame.to_csv(path, index=False)
    return path, frame


def test_ulb_loader_maps_to_schema(tmp_path):
    path, raw = _toy_ulb(tmp_path)
    df = data.load_transactions(path, "ulb")
    for col in schema.REQUIRED_COLUMNS:
        assert col in df.columns
    assert len(df) == len(raw)
    assert df[schema.LABEL].sum() == raw["Class"].sum()
    assert df[schema.TIME].is_monotonic_increasing


def test_unknown_source_raises(tmp_path):
    path, _ = _toy_ulb(tmp_path)
    with pytest.raises(ValueError):
        data.load_transactions(path, "not-a-dataset")


def test_assign_windows_uses_fixed_length_windows():
    df = pd.DataFrame({schema.TIME: [125.0, 0.0, 60.0, 10.0, 59.9]})
    out = data.assign_windows(df, window_seconds=60, time_col=schema.TIME)
    # t - t_min = [125, 0, 60, 10, 59.9] -> floor(/60) = [2, 0, 1, 0, 0]
    assert out[schema.WINDOW].tolist() == [2, 0, 1, 0, 0]
    assert schema.WINDOW not in df.columns  # input not modified


def test_assign_windows_starts_at_earliest_time():
    df = pd.DataFrame({schema.TIME: [5.0, 64.9, 65.0]})
    out = data.assign_windows(df, window_seconds=60, time_col=schema.TIME)
    assert out[schema.WINDOW].tolist() == [0, 0, 1]


def test_reference_split_never_leaks_future_rows():
    df = pd.DataFrame({
        schema.TRANSACTION_ID: range(100),
        schema.TIME: np.random.default_rng(1).permutation(100).astype(float),
        schema.AMOUNT: 1.0,
        schema.LABEL: 0,
    })
    reference, monitoring = data.reference_split(df, reference_frac=0.3)
    assert len(reference) == 30
    assert len(monitoring) == 70
    assert reference[schema.TIME].max() < monitoring[schema.TIME].min()
