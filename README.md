# Tabular NN starter

Small placeholder project for a tabular classification pipeline.
You implement the real logic. The files below are structure, comments, and `TODO` stubs only.

## 1. Create and activate the virtual environment

From this folder (normal disk; not inside a store that blocks executables):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Later sessions:

```bash
source .venv/bin/activate
```

Dependencies are listed in `requirements.txt` (`pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`, `torch`, `jupyter`, `kaggle`).

If this folder is opened as Project Context storage, `python3 -m venv .venv` may fail (no symlinks, no execute bit). Copy the project to a regular folder and run the same commands there.

## 2. Where the data is

- **Primary:** `data/credit_card_fraud_dataset.csv` — Kaggle slug `sarveshchhetri/credit-card-transaction-fraud-data`. Target column: `is_fraud`.
- `data/synthetic.csv` — tiny mixed-type table with a `target` column. Fallback only.
- `data/README.md` — dataset name and Kaggle download commands.

## 3. Order of steps

1. **EDA** — open `notebooks/01_eda.ipynb`. Look at load, describe, missing values, plots, and the target. Fill in the empty cells yourself.
2. **Prepare** — implement `src/prepare.py` (load, split, encode, scale, save arrays/tensors).
3. **Model** — implement `src/model.py` (`nn.Module`).
4. **Train** — implement `src/train.py` (dataloader, loop, checkpoint).
5. **Evaluate** — implement `src/evaluate.py` (load checkpoint, metrics, print).

Suggested command order after the stubs are filled in:

```bash
python -m src.prepare
python -m src.train
python -m src.evaluate
```

Jupyter:

```bash
jupyter notebook notebooks/01_eda.ipynb
```
