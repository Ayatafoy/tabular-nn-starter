"""Tabular neural net stub.

Define the architecture here. Do not put training in this file.
"""

import torch.nn as nn


class TabularNN(nn.Module):
    """Feed-forward net for mixed tabular features.

    TODO: decide input size, hidden sizes, and output size (classes or 1 logit).
    """

    def __init__(self, in_features: int, n_classes: int):
        super().__init__()
        # TODO: store sizes
        # TODO: declare layers for a tabular MLP
        pass

    def forward(self, x):
        """Map a batch of feature rows to class logits.

        TODO: run `x` through the layers and return logits.
        """
        # TODO: implement the forward pass
        raise NotImplementedError("TabularNN.forward is a stub")
