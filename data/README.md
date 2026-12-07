# Data

Datasets are **not** stored in this repository. Download them from their
official sources into this folder; `.gitignore` keeps everything here except
this file out of git. Check each dataset's license before use and do not
re-upload the files anywhere.

These are the same three datasets used by the companion tool
`fraud-stream-detector`. If you already downloaded them there, point the
loaders at that copy instead of downloading again.

| Dataset | Official source | File(s) to place here | License / terms |
|---|---|---|---|
| Credit Card Fraud Detection (ULB) | https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud | `creditcard.csv` | Open Database License (ODbL) 1.0 |
| PaySim synthetic financial dataset | https://www.kaggle.com/datasets/ealaxi/paysim1 | `PS_20174392719_1491204439457_log.csv` | CC BY-SA 4.0 |
| IEEE-CIS Fraud Detection | https://www.kaggle.com/competitions/ieee-fraud-detection/data | `train_transaction.csv`, `train_identity.csv` | Kaggle competition rules (accept on the competition page) |

Confirm the license shown on each source page at download time and record the
date you downloaded each file in `docs/methods.md`.

## Splitting by time

Drift is studied by comparing an earlier *reference* period with later
*monitoring* windows (`data.reference_split`, `data.assign_windows`). Never
shuffle rows before splitting. Injected drift scenarios (`simulate.py`)
modify an in-memory copy only; do not save modified datasets into this
folder under the original file names.

## Downloading with the Kaggle CLI

```bash
pip install kaggle            # needs a Kaggle account and API token
kaggle datasets download -d mlg-ulb/creditcardfraud -p data --unzip
kaggle datasets download -d ealaxi/paysim1 -p data --unzip
kaggle competitions download -c ieee-fraud-detection -p data
```
