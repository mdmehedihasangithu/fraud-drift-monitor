# Method notes

Working notes on design decisions. Write down what you tried, what you chose,
and why, including approaches that did not work. These notes become the
methods section of the write-up.

## 1. Data preparation
- Download dates and file checksums for each dataset:
- Mapping of each dataset to the canonical schema (`schema.py`):
- Reference period length and the time boundaries it produced:
- Monitoring window length (`assign_windows`) and why:

## 2. Feature drift (PSI and KS)
- Binning for PSI (number of quantile bins, handling of ties and empty bins):
- PSI cut-offs used ("moderate", "significant") and their source:
- KS significance level, and whether a multiple-testing correction is used
  across features:
- Features monitored and features excluded:

## 3. Error-rate drift (ADWIN)
- How an "error" is defined (decision threshold, which model):
- ADWIN `delta` values compared:
- Label delay assumed before an error becomes known:

## 4. Simulated drift scenarios
- Scenarios run (mean shift, seasonal spike, new merchant type, error-rate
  change) and their parameters:
- Drift start times and seeds:
- How false alarms per month were counted (drift-free period only):

## 5. Retraining and recovery
- Retraining trigger and training window used after an alarm:
- Metric used for `recovery_ratio` and where it was measured:

## 6. Dashboard report
- What the HTML report shows, and what was left out on purpose:
- Definition of the investigator false-alarm rate (share of alerts that
  were legitimate):

## 7. What did not work
-
