import numpy as np
import pandas as pd

from fraud_drift_monitor import schema, simulate


def _toy():
    return pd.DataFrame({
        schema.TIME: [0.0, 10.0, 20.0, 30.0, 40.0, 50.0],
        schema.AMOUNT: [10.0, 20.0, 30.0, 40.0, 50.0, 60.0],
        "merchant_type": ["grocery"] * 6,
    })


def test_mean_shift_only_after_start():
    df = _toy()
    out = simulate.inject_mean_shift(df, schema.AMOUNT, start_time=30.0, shift=5.0)
    assert out[schema.AMOUNT].tolist() == [10.0, 20.0, 30.0, 45.0, 55.0, 65.0]
    assert df[schema.AMOUNT].tolist() == [10.0, 20.0, 30.0, 40.0, 50.0, 60.0]


def test_seasonal_spike_only_inside_period():
    df = _toy()
    out = simulate.inject_seasonal_spike(df, start_time=10.0, end_time=30.0,
                                         amount_factor=3.0)
    # Times 10 and 20 are in [10, 30); time 30 is not.
    assert out[schema.AMOUNT].tolist() == [10.0, 60.0, 90.0, 40.0, 50.0, 60.0]
    assert df[schema.AMOUNT].tolist() == [10.0, 20.0, 30.0, 40.0, 50.0, 60.0]


def test_new_category_count_and_placement():
    df = _toy()
    out = simulate.inject_new_category(df, "merchant_type", "crypto_exchange",
                                       start_time=20.0, frac=0.5, seed=1)
    # 4 rows at or after time 20; round(0.5 * 4) = 2 get the new value.
    assert (out["merchant_type"] == "crypto_exchange").sum() == 2
    assert out.loc[out[schema.TIME] < 20.0, "merchant_type"].eq("grocery").all()
    assert (df["merchant_type"] == "grocery").all()


def test_new_category_is_reproducible():
    df = _toy()
    a = simulate.inject_new_category(df, "merchant_type", "new", 0.0, 0.5, seed=7)
    b = simulate.inject_new_category(df, "merchant_type", "new", 0.0, 0.5, seed=7)
    pd.testing.assert_frame_equal(a, b)


def test_error_stream_with_certain_rates():
    errors = simulate.simulate_error_stream(3, 4, p_before=0.0, p_after=1.0)
    assert np.asarray(errors).tolist() == [0, 0, 0, 1, 1, 1, 1]


def test_error_stream_is_binary_and_reproducible():
    a = simulate.simulate_error_stream(100, 100, 0.05, 0.3, seed=3)
    b = simulate.simulate_error_stream(100, 100, 0.05, 0.3, seed=3)
    assert len(a) == 200
    assert set(np.unique(a)) <= {0, 1}
    assert np.array_equal(a, b)
