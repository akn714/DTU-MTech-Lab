"""
Cleaning, encoding, scaling and leakage-free splitting.

Split design (important for fairness)
-------------------------------------
Every trained model must be evaluated on data it has never seen. We therefore
split the *sample pool* per class into two **disjoint** parts:

* ``train_pool``  - 65% of each class. The ONLY source of data used to fit the
  scaler in the "fit" sense and to train/retrain the CNN.
* ``stream_pool`` - 35% of each class. Used exclusively to build the ordered
  test stream that is evaluated. Never used for training.

This matches the paper's 65% / 35% train-validation split (Sec. IV-C) and
guarantees that a retrained model cannot have seen the stream it is scored on.

Scaling: the StandardScaler is fitted **once** on the combined train pool, then
applied unchanged to both pools. Fitting it on the train pool only means the
stream sees exactly the same transformation a deployed system would use.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

from .data_loader import BOTIOT_FEATURES, CLASSES

__all__ = [
    "Preprocessor",
    "clean_features",
    "class_index",
    "CLASS_TO_IDX",
    "IDX_TO_CLASS",
]

CLASS_TO_IDX: dict[str, int] = {c: i for i, c in enumerate(CLASSES)}
IDX_TO_CLASS: dict[int, str] = {i: c for c, i in CLASS_TO_IDX.items()}


def class_index(name: str) -> int:
    return CLASS_TO_IDX[name]


def clean_features(df: pd.DataFrame, features: list[str] | None = None) -> pd.DataFrame:
    """Replace inf/NaN with column medians (robust to the heavy-tailed flows).

    Returns a copy so the caller's frame is untouched.
    """
    features = features or BOTIOT_FEATURES
    out = df.copy()
    X = out[features].astype(np.float64)
    X = X.replace([np.inf, -np.inf], np.nan)
    if X.isna().any().any():
        medians = X.median(numeric_only=True)
        X = X.fillna(medians)
    # A column that is entirely NaN would still be NaN; guard against it.
    X = X.fillna(0.0)
    out[features] = X
    return out


@dataclass
class Preprocessor:
    """Fit on the training pool, then transform anything else identically.

    ``log_transform`` applies ``log1p`` before scaling. Bot-IoT flow features
    are extremely heavy-tailed (a few flows carry enormous byte/rate values);
    without the log transform those outliers dominate both the PCA eigen-
    spectrum and the CNN's gradients.
    """

    features: list[str] = field(default_factory=lambda: list(BOTIOT_FEATURES))
    log_transform: bool = True
    scaler: StandardScaler | None = None

    def _raw(self, df: pd.DataFrame) -> np.ndarray:
        """Cleaned feature matrix, with log1p applied if configured."""
        clean = clean_features(df, self.features)
        values = clean[self.features].to_numpy(np.float64)
        if self.log_transform:
            # Guard against tiny negative values (some rate features can dip
            # below zero after cleaning); log1p is undefined for x <= -1.
            values = np.log1p(np.clip(values, 0.0, None))
        return values

    def fit(self, train_df: pd.DataFrame) -> "Preprocessor":
        self.scaler = StandardScaler().fit(self._raw(train_df))
        return self

    def transform(self, df: pd.DataFrame) -> np.ndarray:
        """Return an (n, D) float32 design matrix, scaled."""
        if self.scaler is None:
            raise RuntimeError("Preprocessor must be fitted before transform")
        return self.scaler.transform(self._raw(df)).astype(np.float32)

    def fit_transform(self, df: pd.DataFrame) -> np.ndarray:
        return self.fit(df).transform(df)

    def to_dict(self) -> dict:
        """Serialisable description of the preprocessing configuration."""
        return {
            "features": self.features,
            "log_transform": self.log_transform,
            "scaler_mean": [float(v) for v in self.scaler.mean_],
            "scaler_scale": [float(v) for v in self.scaler.scale_],
            "class_order": CLASSES,
        }


def split_pools(pool: pd.DataFrame, train_fraction: float = 0.65,
                seed: int = 42) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Per class, split into disjoint train / stream pools.

    Splitting per class (not globally) keeps the class proportions of each pool
    stable, so the stream can be built from any concept mix.
    """
    rng = np.random.default_rng(seed)
    train_parts, stream_parts = [], []
    for cls in CLASSES:
        rows = pool[pool["category"] == cls]
        n = len(rows)
        perm = rng.permutation(n)
        n_train = int(round(train_fraction * n))
        train_parts.append(rows.iloc[perm[:n_train]])
        stream_parts.append(rows.iloc[perm[n_train:]])
    train_pool = pd.concat(train_parts, ignore_index=True)
    stream_pool = pd.concat(stream_parts, ignore_index=True)
    return train_pool, stream_pool
