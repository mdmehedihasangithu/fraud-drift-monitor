# fraud-drift-monitor

**Detects when transaction patterns shift enough that a fraud model is no longer reliable, and tracks the false-alarm rate investigators experience.**

![tests](https://github.com/mdmehedihasangithu/fraud-drift-monitor/actions/workflows/tests.yml/badge.svg)
License: Apache-2.0 · Status: in development (pre-release)

## Problem

A fraud model is trained on past transactions, but payment traffic keeps
changing: new merchant types appear, holiday spending spikes, and fraudsters
change tactics once they are blocked. A model that was accurate at launch can
quietly degrade, and the first people to notice are usually the
investigators, who find that more and more of their alerts are legitimate
customers.

This tool watches for that change in two ways. It compares the distribution
of each input feature in recent traffic with a reference period (Population
Stability Index and Kolmogorov–Smirnov tests), and it watches the model's
error stream for a change in error rate (ADWIN). Because real drift has no
recorded start time, it also injects simulated drift of a known kind at a
known time, so detectors can be scored on how fast they react and how often
they raise false drift alarms. Alongside drift, it tracks the share of
alerts that turn out to be legitimate, month by month, and writes everything
to an HTML report.

It is part of an open-source program on secure, explainable AI for real-time
risk detection in U.S. financial and healthcare information systems, and
builds on:

> Hasan, M. M., & Fardous, M. (2022). Advanced computing-enabled secure
> financial information systems for real-time fraud detection in US digital
> payments: A quantitative analysis. *American Journal of Advanced Technology
> and Engineering Solutions, 2*(02), 97–133.

The companion tool `fraud-stream-detector` produces the fraud scores this
tool monitors; both use the same column names.

## Installation

```bash
git clone https://github.com/mdmehedihasangithu/fraud-drift-monitor.git
cd fraud-drift-monitor
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
pip install -e .
pytest
```

Requires Python 3.12 or later.

## Quick start (planned API for v0.1)

```python
from fraud_drift_monitor import data, drift, detectors, simulate, dashboard

df = data.load_transactions("data/creditcard.csv", source="ulb")
reference, monitoring = data.reference_split(df, reference_frac=0.3)

# Inject a known drift: amounts scaled up for one day, starting at t0
t0 = monitoring["event_time"].quantile(0.5)
monitoring = simulate.inject_seasonal_spike(monitoring, t0, t0 + 86_400, amount_factor=2.0)

features = [f"V{i}" for i in range(1, 29)] + ["amount"]
windows = data.assign_windows(monitoring, window_seconds=3_600)
for w, current in windows.groupby("window"):
    table = drift.feature_drift_table(reference, current, features)
    print(w, table.loc[table["drifted"], "feature"].tolist())

# Error-rate drift with ADWIN (errors = 1 where the model's decision was wrong)
errors = simulate.simulate_error_stream(5_000, 5_000, p_before=0.02, p_after=0.08)
alarms = detectors.run_error_monitor(errors)
print("Detection delay (events):", detectors.detection_delay(alarms, drift_start=5_000))

html = dashboard.render_html_report(table, dashboard.monthly_alert_summary(scored),
                                    out_path="results/drift_report.html")
```

(`scored` is a frame of transactions with model alerts, for example from
`fraud-stream-detector`.)

## Datasets

Only public or synthetic data is used. Nothing is redistributed in this
repository; see [data/README.md](data/README.md) for download links and
licenses. Each dataset is split by time, so the monitoring period is later
than the reference period, and drift is either natural (what changed over
the dataset's time span) or injected with `simulate.py`.

| Dataset | Rows | Time span | Notes |
|---|---|---|---|
| Credit Card Fraud Detection (ULB) | 284,807 | 2 days | Short span; mainly used with injected drift |
| PaySim synthetic mobile money | ~6.4 million | 744 hourly steps (~1 month) | Simulated from real logs |
| IEEE-CIS Fraud Detection | ~590,000 | ~6 months | Longest span; most natural drift; competition license |

## Evaluation

| Metric | Why it matters |
|---|---|
| Time to detect injected drift | How long a degraded model keeps running before anyone is told |
| False drift alarms per month | Alarms on drift-free data waste retraining effort and erode trust |
| Recovery of model accuracy after retraining | Whether acting on the alarm actually helps |
| Alert false-alarm rate per month | The share of alerts investigators review that are legitimate |

Drift thresholds (PSI cut-off, KS significance level, ADWIN `delta`) are
chosen on drift-free reference data, then scored on separate scenarios.

## Results

No results yet. This table will be filled from `results/` once experiments
are run, with the commit and random seed used for each row.

| Dataset | Scenario | Detector | Detection delay | False alarms / month | Accuracy recovered |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

## Limitations

- Injected drift is a simplification; real drift is often gradual, mixed,
  and tied to fraudster behaviour that no simulation captures.
- The public datasets cover days to months, not years, so seasonal effects
  are simulated rather than observed.
- ADWIN on the error stream needs labels, and fraud labels arrive late
  (after chargebacks); detection delay in practice includes that label
  delay.
- PSI and KS on many features at once will raise some alarms by chance;
  the false-alarm rate depends on how many features are monitored.

## Responsible use

This is research software for decision support. A drift alarm is a prompt
for people to investigate, not an automatic signal to retrain or to change
decline rules. Retrained models should be re-validated, including for
unequal error rates across customer groups, before they replace the current
one.

## How to cite

Use the "Cite this repository" button on GitHub, which reads
[CITATION.cff](CITATION.cff). Each release is archived on Zenodo with a DOI.

## License

Apache License 2.0. See [LICENSE](LICENSE).
