"""Train the tabular model.

Expected flow: load prepared arrays -> dataloader -> loop -> save checkpoint.
"""

from pathlib import Path

CHECKPOINT_PATH = Path(__file__).resolve().parent.parent / "checkpoints" / "model.pt"


def make_dataloader(split: str = "train"):
    """Build a DataLoader for one split.

    TODO: load the arrays/tensors written by `prepare.py`.
    TODO: wrap them in a Dataset and return a DataLoader.
    """
    # TODO: return a dataloader for `split`
    pass


def train_one_epoch(model, dataloader, optimizer, criterion):
    """Run one training epoch.

    TODO: iterate batches, compute loss, update weights.
    """
    # TODO: training loop body for one epoch
    pass


def train_loop(n_epochs: int = 10):
    """Create model/opt/loss and run epochs.

    TODO: instantiate TabularNN, optimizer, and loss.
    TODO: call train_one_epoch, optionally validate each epoch.
    """
    # TODO: full train loop
    pass


def save_checkpoint(model, path: Path = CHECKPOINT_PATH):
    """Write model weights to disk.

    TODO: create the parent folder if needed and save the state dict.
    """
    # TODO: save checkpoint
    pass


def main():
    """Train, then save a checkpoint."""
    # TODO: train_loop then save_checkpoint
    pass


if __name__ == "__main__":
    main()
