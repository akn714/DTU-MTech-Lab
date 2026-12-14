"""Tests for the DRPM detector (paper Algorithm 1)."""
from __future__ import annotations

import numpy as np
import pytest

from src.drpm import DRPM
from src.evaluation import drift_metrics, match_drifts


def _two_concepts(n1: int, n2: int, dim: int, seed: int = 0,
                  shift: float = 12.0):
    """Data whose second half is displaced into a new direction."""
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(n1, dim))
    B = rng.normal(size=(n2, dim))
    # Push B along a direction the first concept's PCA will not capture.
    direction = np.zeros(dim)
    direction[-1] = shift
    return np.vstack([A, B + direction]), n1


def test_detects_a_large_abrupt_drift():
    X, true_pos = _two_concepts(1200, 1200, dim=10)
    detector = DRPM(sigma=600, gamma=200, step=50, p=3, alpha=0.05,
                    rel_threshold=1.0, anomaly_threshold=0.08)
    detector.run(X)
    detected = detector.detected_positions()
    assert detected, "DRPM failed to detect an obvious drift"
    # At least one detection must land close after the true change.
    first = min(d for d in detected if d >= true_pos)
    assert true_pos <= first <= true_pos + 500


def test_no_drift_on_stationary_data():
    """Stationary data must not produce a stream of false alarms."""
    rng = np.random.default_rng(11)
    X = rng.normal(size=(2000, 8))
    detector = DRPM(sigma=600, gamma=200, step=50, p=3, alpha=0.05,
                    rel_threshold=1.0, anomaly_threshold=0.08)
    detector.run(X)
    assert detector.detected_positions() == []


def test_parameter_validation():
    with pytest.raises(ValueError):
        DRPM(sigma=100, gamma=200)   # gamma must be smaller than sigma
    with pytest.raises(ValueError):
        DRPM(step=0)


def test_stream_too_short_raises():
    X = np.random.default_rng(12).normal(size=(50, 5))
    detector = DRPM(sigma=100, gamma=80, step=20, p=2)
    with pytest.raises(ValueError):
        detector.run(X)


def test_bad_p_raises():
    X = np.random.default_rng(13).normal(size=(500, 5))
    detector = DRPM(sigma=200, gamma=100, step=50, p=5)
    with pytest.raises(ValueError):
        detector.run(X)


def test_trace_is_recorded():
    X = np.random.default_rng(14).normal(size=(800, 6))
    detector = DRPM(sigma=200, gamma=100, step=50, p=2)
    detector.run(X)
    assert len(detector.trace) > 0
    for entry in detector.trace:
        assert entry.window_end > entry.window_start
        assert np.isfinite(entry.q1) and np.isfinite(entry.q2)


def test_detector_does_not_use_labels():
    """The API takes only features - there is no label argument to leak."""
    import inspect

    params = inspect.signature(DRPM.run).parameters
    assert list(params) == ["self", "X"]


def test_match_drifts_tolerates_delay():
    m = match_drifts([1000, 2000], [1050, 2200], tolerance=600)
    assert m["tp"] == 2 and m["fp"] == 0 and m["fn"] == 0
    assert m["delays"] == [50, 200]


def test_match_drifts_rejects_early_detection():
    """A detection *before* the drift happened cannot be a true positive."""
    m = match_drifts([1000], [900], tolerance=600)
    assert m["tp"] == 0 and m["fp"] == 1


def test_drift_metrics_counts_misses_and_false_alarms():
    m = drift_metrics([1000, 2000], [1100, 5000], tolerance=600)
    assert m["tp"] == 1 and m["fp"] == 1 and m["fn"] == 1
    assert m["precision"] == pytest.approx(0.5)
    assert m["recall"] == pytest.approx(0.5)
    assert m["f1"] == pytest.approx(0.5)
