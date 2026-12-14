"""Tests for the residual projection math (paper Section III-B)."""
from __future__ import annotations

import numpy as np
import pytest

from src.residual_projection import (
    ResidualProjector,
    project_residual,
    q_statistic_threshold,
    spe,
)


def test_projection_removes_principal_subspace():
    """X (I - U U^T) must have zero component along every retained direction."""
    rng = np.random.default_rng(0)
    X = rng.normal(size=(200, 6))
    # Orthonormal basis of a 2-D subspace.
    U, _ = np.linalg.qr(rng.normal(size=(6, 2)))
    residual = project_residual(X, U)
    # Projection of the residual back onto U must be ~0.
    along = residual @ U
    assert np.allclose(along, 0.0, atol=1e-10)


def test_projection_shapes():
    """Dimension check: (m, D) @ (I - U U^T) -> (m, D)."""
    rng = np.random.default_rng(1)
    X = rng.normal(size=(17, 9))
    U, _ = np.linalg.qr(rng.normal(size=(9, 4)))
    assert project_residual(X, U).shape == (17, 9)


def test_projection_with_full_basis_is_zero():
    """If U spans all of R^D, the residual space is trivial."""
    rng = np.random.default_rng(2)
    X = rng.normal(size=(50, 4))
    U, _ = np.linalg.qr(rng.normal(size=(4, 4)))
    assert np.allclose(project_residual(X, U), 0.0, atol=1e-10)
    assert spe(X, U) == pytest.approx(0.0, abs=1e-10)


def test_feature_dimension_mismatch_raises():
    rng = np.random.default_rng(3)
    X = rng.normal(size=(10, 5))
    U, _ = np.linalg.qr(rng.normal(size=(4, 2)))
    with pytest.raises(ValueError):
        project_residual(X, U)


def test_spe_is_sum_of_squared_residuals():
    rng = np.random.default_rng(4)
    X = rng.normal(size=(30, 7))
    U, _ = np.linalg.qr(rng.normal(size=(7, 3)))
    residual = project_residual(X, U)
    assert spe(X, U) == pytest.approx(float(np.sum(residual ** 2)))


def test_q_statistic_is_positive_and_finite():
    rng = np.random.default_rng(5)
    ev = np.sort(rng.gamma(2.0, size=10))[::-1]
    q = q_statistic_threshold(ev, p=4, alpha=0.01)
    assert np.isfinite(q)
    assert q > 0


def test_q_statistic_needs_residual_eigenvalues():
    ev = np.array([5.0, 4.0, 3.0])
    with pytest.raises(ValueError):
        q_statistic_threshold(ev, p=3, alpha=0.01)


def test_projector_fit_and_orthonormality():
    rng = np.random.default_rng(6)
    S = rng.normal(size=(500, 8))
    proj = ResidualProjector(p=3, alpha=0.01).fit(S)
    assert proj.U_.shape == (8, 3)
    # Columns must be orthonormal.
    assert np.allclose(proj.U_.T @ proj.U_, np.eye(3), atol=1e-10)
    # Eigenvalues sorted descending.
    assert np.all(np.diff(proj.eigenvalues_) <= 1e-12)


def test_projector_rejects_bad_p():
    S = np.random.default_rng(7).normal(size=(100, 5))
    with pytest.raises(ValueError):
        ResidualProjector(p=0).fit(S)
    with pytest.raises(ValueError):
        ResidualProjector(p=5).fit(S)


def test_anomaly_fraction_is_a_proportion():
    rng = np.random.default_rng(8)
    S = rng.normal(size=(400, 6))
    proj = ResidualProjector(p=3, alpha=0.01).fit(S)
    frac = proj.window_statistic(S, aggregation="anomaly_fraction")
    assert 0.0 <= frac <= 1.0
    # A window drawn from the reference concept should be roughly at the
    # significance level, not wildly above it.
    assert frac < 0.25


def test_anomaly_fraction_detects_shifted_data():
    """A distribution shifted into a new direction must look more anomalous."""
    rng = np.random.default_rng(9)
    S = rng.normal(size=(600, 6))
    proj = ResidualProjector(p=2, alpha=0.01).fit(S)
    # Shift along a direction orthogonal to the first two principal axes.
    shifted = S + 8.0 * rng.normal(size=6)
    frac_ref = proj.window_statistic(S, "anomaly_fraction")
    frac_shifted = proj.window_statistic(shifted, "anomaly_fraction")
    assert frac_shifted > frac_ref
