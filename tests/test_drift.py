import math

import numpy as np
import pandas as pd
import pytest

from fraud_drift_monitor import drift

INF = float("inf")


def test_psi_of_identical_samples_is_zero():
    x = np.random.default_rng(0).normal(size=500)
    assert drift.psi(x, x, bins=10) == pytest.approx(0.0, abs=1e-12)


def test_psi_with_explicit_edges():
    reference = [1, 2, 3, 4, 5, 6, 7, 8]     # shares 0.25 in each bin
    current = [1, 1, 2, 2, 3, 4, 5, 8]       # shares 0.5, 0.25, 0.125, 0.125
    edges = [-INF, 2.5, 4.5, 6.5, INF]
    # (0.5-0.25)ln2 + 0 + 2 * (0.125-0.25)ln(0.5) = 0.5 * ln 2
    expected = 0.5 * math.log(2)
    assert drift.psi(reference, current, bins=edges) == pytest.approx(expected)


def test_psi_with_quantile_bins():
    # Quartile edges of 1..8 are 2.75, 4.5, 6.25: same bins as above.
    reference = [1, 2, 3, 4, 5, 6, 7, 8]
    current = [1, 1, 2, 2, 3, 4, 5, 8]
    assert drift.psi(reference, current, bins=4) == pytest.approx(0.5 * math.log(2))


def test_psi_clips_empty_bins_to_eps():
    reference = [1, 1, 2, 2]                 # shares 0.5, 0.5, 0.0
    current = [1, 2, 3, 3]                   # shares 0.25, 0.25, 0.5
    edges = [-INF, 1.5, 2.5, INF]
    eps = 1e-4
    expected = (2 * (0.25 - 0.5) * math.log(0.25 / 0.5)
                + (0.5 - eps) * math.log(0.5 / eps))
    value = drift.psi(reference, current, bins=edges, eps=eps)
    assert math.isfinite(value)
    assert value == pytest.approx(expected)


def test_ks_test_separated_samples():
    pytest.importorskip("scipy")
    result = drift.ks_test([1, 2, 3, 4], [5, 6, 7, 8])
    assert result.statistic == pytest.approx(1.0)
    # Exact two-sided p-value for complete separation, n = m = 4: 2 / C(8, 4)
    assert result.p_value == pytest.approx(2 / 70)


def test_ks_test_identical_samples():
    pytest.importorskip("scipy")
    result = drift.ks_test([1, 2, 3, 4], [1, 2, 3, 4])
    assert result.statistic == pytest.approx(0.0)
    assert result.p_value == pytest.approx(1.0)


def test_feature_drift_table_flags_only_the_shifted_feature():
    pytest.importorskip("scipy")
    rng = np.random.default_rng(0)
    reference = pd.DataFrame({"stable": rng.normal(size=300),
                              "moved": rng.normal(size=300)})
    current = reference.copy()
    current["moved"] = current["moved"] + 3.0
    table = drift.feature_drift_table(reference, current, ["stable", "moved"])
    assert table["feature"].tolist() == ["stable", "moved"]
    assert set(table.columns) >= {"feature", "psi", "ks_statistic",
                                  "ks_p_value", "drifted"}
    assert table["drifted"].tolist() == [False, True]
    assert table.loc[0, "psi"] == pytest.approx(0.0, abs=1e-12)
    assert table.loc[1, "psi"] >= 0.2
