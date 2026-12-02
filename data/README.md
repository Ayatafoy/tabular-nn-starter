# Data

## Primary dataset: credit card transaction fraud

**File:** `credit_card_fraud_dataset.csv`

**Name:** Credit Card Transaction Fraud Data

**Kaggle slug:** `sarveshchhetri/credit-card-transaction-fraud-data`

**URL:** https://www.kaggle.com/datasets/sarveshchhetri/credit-card-transaction-fraud-data

**Target:** `is_fraud`

This checkout already has the extracted CSV in this folder. Use it as the main table for EDA, prepare, train, and eval.

## Always available: synthetic table

`synthetic.csv` is a tiny generated table (a few hundred rows).

It has mixed numeric and categorical columns plus a binary target (`target`).
Use it only as a tiny fallback if you want a small file to test the pipeline.

## How to download from Kaggle (placeholder commands)

Set credentials first if the public download does not work (one of these):

```bash
# option A: environment variables
export KAGGLE_USERNAME="YOUR_KAGGLE_USERNAME"
export KAGGLE_KEY="YOUR_KAGGLE_KEY"

# option B: token file
# put kaggle.json in ~/.kaggle/kaggle.json
```

Then, from the project root:

```bash
source .venv/bin/activate
kaggle datasets download -d sarveshchhetri/credit-card-transaction-fraud-data -p data/
unzip data/credit-card-transaction-fraud-data.zip -d data/
rm data/credit-card-transaction-fraud-data.zip
```

Keep extracted files under `data/`.

## Other files in this folder

- `Iris.csv`, `iris.zip`, `database.sqlite` — leftover small Iris download from the first scaffold. Not the primary dataset.
