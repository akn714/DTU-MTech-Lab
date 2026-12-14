"""
A lightweight 1D CNN for multi-class flow classification, CPU only.

Why a 1D CNN on tabular data?
-----------------------------
The paper uses a CNN and an LSTM on Bot-IoT (Section IV-C). Here we implement
only the CNN (the LSTM is out of scope for this reduced implementation). A 1D
CNN treats the D selected features as a length-D signal and learns local
combinations of adjacent features - the features happen to be ordered so that
related statistics (min/mean/max/stddev, srate/drate, the two connection
counts) sit next to each other, which makes the convolution meaningful.

Architecture
------------
    input (D) -> reshape (1, D)
      Conv1d(1 -> 32, k=3) -> BatchNorm -> ReLU
      Conv1d(32 -> 64, k=3) -> BatchNorm -> ReLU
      MaxPool1d(2) -> Dropout
      Flatten -> Linear -> ReLU -> Dropout -> Linear(num_classes)

Input is standardised (zero mean, unit variance), so BatchNorm on the first
convolution is a slight redundancy but keeps training stable.
"""
from __future__ import annotations

import torch
import torch.nn as nn

__all__ = ["LightweightCNN"]


class LightweightCNN(nn.Module):
    """1D CNN for tabular flow classification."""

    def __init__(
        self,
        n_features: int,
        n_classes: int,
        conv_channels: tuple[int, int] = (32, 64),
        kernel_size: int = 3,
        dropout: float = 0.3,
    ) -> None:
        super().__init__()
        c1, c2 = conv_channels
        # Same padding keeps the length D through both convolutions, so the
        # flatten size is deterministic: c2 * floor(D / 2).
        pad = kernel_size // 2
        self.features = nn.Sequential(
            nn.Conv1d(1, c1, kernel_size, padding=pad),
            nn.BatchNorm1d(c1),
            nn.ReLU(),
            nn.Conv1d(c1, c2, kernel_size, padding=pad),
            nn.BatchNorm1d(c2),
            nn.ReLU(),
            nn.MaxPool1d(2),
            nn.Dropout(dropout),
        )
        pooled_len = n_features // 2
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(c2 * pooled_len, 128),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(128, n_classes),
        )
        self.n_features = n_features
        self.n_classes = n_classes

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (batch, n_features) -> (batch, 1, n_features)
        if x.dim() == 2:
            x = x.unsqueeze(1)
        return self.classifier(self.features(x))
