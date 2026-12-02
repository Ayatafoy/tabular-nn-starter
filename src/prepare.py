"""Prepare tabular data for the neural net.

Fill in each stub. Do not leave raw strings in tensors:
load -> split -> encode categoricals -> scale numerics -> save arrays/tensors.
"""

from pathlib import Path

# TODO: choose the input table (synthetic fallback vs a Kaggle file under data/)
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "synthetic.csv"
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"


def load_raw(path: Path = DATA_PATH):
    """Load the CSV into a table.

    TODO: read `path` and return a DataFrame (or similar).
    """
    # TODO: load the file at `path`
    pass


def split_features_and_target(df):
    """Split rows into train/val/test and separate X from y.

    TODO: hold out validation and test sets.
    TODO: keep the target column out of the feature matrix.
    """
    # TODO: split rows and columns
    pass


def encode_categoricals(train, val, test):
    """Turn categorical columns into numbers.

    TODO: fit encoders on train only, then transform val and test.
    """
    # TODO: encode category columns
    pass


def scale_numerics(train, val, test):
    """Scale numeric columns.

    TODO: fit scalers on train only, then transform val and test.
    """
    # TODO: scale numeric columns
    pass


def save_arrays(train, val, test, out_dir: Path = OUTPUT_DIR):
    """Save features and labels as arrays or tensors.

    TODO: write train/val/test X and y under `out_dir`.
    """
    # TODO: create out_dir if needed and save tensors/arrays
    pass


def main():
    """Run the prepare steps in order."""
    # TODO: load_raw -> split_features_and_target -> encode_categoricals
    # TODO: -> scale_numerics -> save_arrays
    pass


if __name__ == "__main__":
    main()
