# Roadmap to v0.1

Project A, tool A2. Work begins **December 2026**. Every function below
currently raises `NotImplementedError`, and its tests are skipped until you
implement it; once implemented, the tests run and must pass.

## Before you start
- [x] GitHub repository created and this starter kit pushed as the first
      commit.
- [ ] Add your ORCID iD to CITATION.cff.
- [ ] Create a virtual environment, install `requirements.txt`, and confirm
      `pytest` runs. If pip reports a version conflict, adjust the pins and
      note the change in CHANGELOG.md.
- [ ] Connect the repository to Zenodo (zenodo.org → GitHub → enable this
      repo) so each GitHub release gets a DOI.

## Weeks 1–4: drift metrics
- [ ] `data.load_transactions` (ULB, PaySim, IEEE-CIS)
- [ ] `data.assign_windows`, `data.reference_split`
- [ ] `drift.psi`, `drift.ks_test`, `drift.feature_drift_table`
- [ ] `detectors.ErrorRateMonitor.update`, `detectors.run_error_monitor`
- [ ] Notebook `01_natural_drift.ipynb`: PSI and KS per window on IEEE-CIS;
      table saved to `results/`

## Weeks 5–8: drift simulations
- [ ] `simulate.inject_mean_shift`, `simulate.inject_seasonal_spike`,
      `simulate.inject_new_category`, `simulate.simulate_error_stream`
- [ ] `detectors.detection_delay`, `detectors.count_false_alarms`,
      `detectors.false_alarms_per_month`, `detectors.recovery_ratio`
- [ ] Notebook `02_injected_drift.ipynb`: detection delay and false alarms
      per month for each scenario and detector, over several seeds; table
      saved to `results/`
- [ ] Retraining experiment: accuracy before drift, after drift, and after
      retraining; recovery table saved to `results/`

## Weeks 9–12: dashboard report, release
- [ ] `dashboard.alert_false_alarm_rate`, `dashboard.monthly_alert_summary`
- [ ] `dashboard.plot_psi_over_time`, `dashboard.render_html_report`
- [ ] Example report generated from public data and saved to `results/`
- [ ] Fill the Results table in README.md from `results/`
- [ ] Complete `docs/methods.md`, including what did not work
- [ ] Update CHANGELOG.md, set `version` in pyproject.toml and CITATION.cff
      to 0.1.0, and publish GitHub release `v0.1.0` (Zenodo mints the DOI)
- [ ] Add the DOI to CITATION.cff and README.md
- [ ] Short methods write-up or preprint that cites the repository and DOI

## Ground rules
- Commit your own work as you go; never backdate commits or releases.
- Public or synthetic data only; never commit data files.
- Report results honestly, including limitations and negative results.
