"""Tests for cleaning, encoding, scaling and the leakage-free split."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from src.data_loader import BOTIOT_FEATURES, CLASSES
from src.preprocessing import (
    CLASS_TO_IDX,
    IDX_TO_CLASS,
    Preprocessor,
    class_index,
    clean_features,
    split_pools,
)


def _toy_frame(n_per_class: int = 40, seed: int = 0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for cls in CLASSES:
        for _ in range(n_per_class):
            row = {f: rng.normal(size=1)[0] for f in BOTIOT_FEATURES}
            row["category"] = cls
            rows.append(row)
    return pd.DataFrame(rows)


def test_class_mapping_is_consistent():
    assert set(CLASS_TO_IDX) == set(CLASSES)
    for name, idx in CLASS_TO_IDX.items():
        assert IDX_TO_CLASS[idx] == name
        assert class_index(name) == idx


def test_clean_features_removes_inf_and_nan():
    df = _toy_frame(5)
    df.loc[0, BOTIOT_FEATURES[0]] = np.inf
    df.loc[1, BOTIOT_FEATURES[1]] = -np.inf
    df.loc[2, BOTIOT_FEATURES[2]] = np.nan
    cleaned = clean_features(df)
    values = cleaned[BOTIOT_FEATURES].to_numpy()
    assert np.isfinite(values).all()


def test_clean_features_does_not_mutate_input():
    df = _toy_frame(3)
    df.loc[0, BOTIOT_FEATURES[0]] = np.inf
    before = df[BOTIOT_FEATURES].to_numpy().copy()
    clean_features(df)
    after = df[BOTIOT_FEATURES].to_numpy()
    # inf stays inf in the caller's frame
    assert np.isinf(after[0, 0])
    assert np.array_equal(before, after, equal_nan=True)


def test_scaler_standardises_training_data():
    df = _toy_frame(60)
    pre = Preprocessor(log_transform=False).fit(df)
    X = pre.transform(df)
    assert X.shape == (len(df), len(BOTIOT_FEATURES))
    assert np.allclose(X.mean(axis=0), 0.0, atol=1e-5)
    assert np.allclose(X.std(axis=0), 1.0, atol=1e-4)


def test_scaler_is_not_refit_on_new_data():
    """The stream must be transformed with the training statistics."""
    train = _toy_frame(60, seed=0)
    other = _toy_frame(60, seed=1)
    # Scale only the feature columns - multiplying the whole frame would also
    # scale the string `category` column.
    other[BOTIOT_FEATURES] = other[BOTIOT_FEATURES] * 3.0
    other["category"] = train["category"].values
    pre = Preprocessor(log_transform=False).fit(train)
    X_other = pre.transform(other)
    # If the scaler had been refitted, this new data would also be unit
    # variance; it must instead stay around a mean of ~3.
    assert not np.allclose(X_other.mean(axis=0), 0.0, atol=1e-2)


def test_log_transform_handles_zero_and_negatives():
    df = _toy_frame(10)
    # Force a zero and a negative value into a feature.
    df.loc[df.index[0], BOTIOT_FEATURES[0]] = 0.0
    df.loc[df.index[1], BOTIOT_FEATURES[1]] = -5.0
    pre = Preprocessor(log_transform=True).fit(df)
    X = pre.transform(df)
    assert np.isfinite(X).all()


def test_split_pools_are_disjoint():
    df = _toy_frame(50)
    train, stream = split_pools(df, train_fraction=0.65, seed=42)
    # No record may appear in both pools: compare full feature rows.
    train_keys = {tuple(r) for r in train[BOTIOT_FEATURES].to_numpy()}
    stream_keys = {tuple(r) for r in stream[BOTIOT_FEATURES].to_numpy()}
    assert train_keys.isdisjoint(stream_keys)


def test_split_pools_preserve_all_records():
    df = _toy_frame(50)
    train, stream = split_pools(df, train_fraction=0.65, seed=42)
    assert len(train) + len(stream) == len(df)


def test_split_pools_split_per_class():
    df = _toy_frame(50)
    train, stream = split_pools(df, train_fraction=0.65, seed=42)
    for cls in CLASSES:
        assert (train["category"] == cls).sum() > 0
        assert (stream["category"] == cls).sum() > 0


def test_split_is_reproducible():
    df = _toy_frame(30)
    a1, b1 = split_pools(df, 0.65, seed=7)
    a2, b2 = split_pools(df, 0.65, seed=7)
    pd.testing.assert_frame_equal(a1.reset_index(drop=True),
                                  a2.reset_index(drop=True))
    pd.testing.assert_frame_equal(b1.reset_index(drop=True),
                                  b2.reset_index(drop=True))


def test_transform_before_fit_raises():
    pre = Preprocessor()
    with pytest.raises(RuntimeError):
        pre.transform(_toy_frame(3))
