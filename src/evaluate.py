"""Evaluate a trained checkpoint.

Expected flow: load model + test arrays -> metrics -> print.
"""

from pathlib import Path

CHECKPOINT_PATH = Path(__file__).resolve().parent.parent / "checkpoints" / "model.pt"


def load_model(path: Path = CHECKPOINT_PATH):
    """Load TabularNN weights from a checkpoint.

    TODO: recreate the same architecture used in training.
    TODO: load the state dict and set eval mode.
    """
    # TODO: load the checkpoint into a model
    pass


def compute_metrics(model, split: str = "test"):
    """Score the model on one split.

    TODO: load that split's arrays/tensors.
    TODO: run inference and compute classification metrics (for example accuracy).
    """
    # TODO: compute metrics (no formulas here — you add them)
    pass


def print_report(metrics):
    """Print metric names and values.

    TODO: format and print whatever `compute_metrics` returns.
    """
    # TODO: print the report
    pass


def main():
    """Load checkpoint, score, print."""
    # TODO: load_model -> compute_metrics -> print_report
    pass


if __name__ == "__main__":
    main()
