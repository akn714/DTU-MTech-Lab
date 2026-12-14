"""
Residual subspace projection, SPE and the Q-statistic threshold.

This is the mathematical core of the paper (Section III-B). Everything here is
pure NumPy and is fully deterministic.

Notation used throughout
------------------------
Let the *reference* data matrix be

    S  in R^{n x D}     n samples (rows), D features (columns), centralized.

The covariance matrix is

    Sigma_S = (1/n) S^T S   in R^{D x D}

and its eigen-decomposition is

    Sigma_S = U Lambda U^T .

We keep the first `p` eigenvectors as the *principal subspace*

    U   in R^{D x p}    (orthonormal columns, U^T U = I_p)

The projection matrix onto that principal subspace is

    P_principal = U U^T          in R^{D x D}   (rank p)
    P_residual  = I - U U^T      in R^{D x D}   (rank D - p, I is D x D)

Projecting any data matrix X in R^{m x D} onto the residual subspace gives

    proj_residual = X (I - U U^T)    in R^{m x D}

Note the dimension bookkeeping in the paper's Eq. (2): `S(I - UU^T)` is the
(n x D) @ (D x D) = (n x D) product, i.e. the *rows* (samples) are projected.
Pre-multiplying by U^T would instead give (D x p) coefficients; that is a
different quantity (the principal scores) and is not what is used here.

The Squared Prediction Error of a batch of samples is the *sum of squared
residuals over all samples and features*:

    SPE = ||proj_residual||_F^2 = sum over samples of ||x_i (I - UU^T)||_2^2

The paper compares "anomalous quantities" between windows, so it is an
aggregate over the window, not a per-sample value.

The Q-statistic threshold (Eq. 3) is computed from the *non-principal*
eigenvalues lambda_{p+1} .. lambda_D:

    theta_i = sum_{j=p+1}^{D} lambda_j^i       for i = 1, 2, 3
    h0      = 1 - (2 * theta_1 * theta_3) / (3 * theta_2^2)
    Q_alpha = theta_1 * [ (c_alpha * sqrt(2 * theta_2 * h0^2) / theta_1)
                          + 1 + (theta_2 * h0 * (h0 - 1)) / theta_1^2 ]^(1/h0)

where c_alpha is the (1 - alpha) standard-normal quantile, i.e. the value of
the standard normal CDF at 1 - alpha. (The paper writes `c_alpha = 1 - alpha`
and calls it the confidence level; the standard Jackson/Mudholkar Q-statistic
uses the normal quantile at that level. We document this as an assumption.)
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy import stats

__all__ = [
    "ResidualProjector",
    "q_statistic_threshold",
    "spe",
    "project_residual",
]


def project_residual(X: np.ndarray, U: np.ndarray) -> np.ndarray:
    """Return X (I - U U^T).

    Parameters
    ----------
    X : (m, D) array_like
        Data matrix whose rows are samples. Must use the same centering as the
        matrix that produced ``U``.
    U : (D, p) array_like
        Orthonormal principal-component basis.

    Returns
    -------
    (m, D) ndarray
        The residual component of each sample.

    Dimensions
    ----------
    X (m x D) @ (I - U U^T) (D x D) -> (m x D)
    """
    X = np.asarray(X, dtype=np.float64)
    U = np.asarray(U, dtype=np.float64)
    if X.ndim != 2 or U.ndim != 2:
        raise ValueError("X and U must be 2-D")
    if X.shape[1] != U.shape[0]:
        raise ValueError(
            f"Feature mismatch: X has {X.shape[1]} features but U has "
            f"{U.shape[0]} rows. U must be (D x p) with D == X.shape[1]."
        )
    # I - U U^T is (D x D). We never materialise it; we apply it to X directly,
    # which is cheaper and numerically equivalent: X - (X @ U) @ U^T.
    scores = X @ U            # (m x D) @ (D x p) -> (m x p)  principal scores
    return X - scores @ U.T   # (m x p) @ (p x D) -> (m x D)


def spe(X: np.ndarray, U: np.ndarray) -> float:
    """Squared Prediction Error = ||X (I - U U^T)||_F^2 (sum over all cells)."""
    residual = project_residual(X, U)
    return float(np.sum(residual * residual))


def q_statistic_threshold(eigenvalues: np.ndarray, p: int,
                          alpha: float = 0.001) -> float:
    """Q-statistic threshold Q_alpha from Eq. (3).

    Parameters
    ----------
    eigenvalues : (D,) array_like
        Eigenvalues of the covariance matrix, sorted descending.
    p : int
        Number of retained principal components. Non-principal eigenvalues are
        ``eigenvalues[p:]``.
    alpha : float
        Significance level (desired false-alarm rate), e.g. 0.001.

    Returns
    -------
    float
        The threshold. An anomaly is flagged when SPE > Q_alpha.
    """
    ev = np.sort(np.asarray(eigenvalues, dtype=np.float64))[::-1]
    D = ev.size
    tail = ev[p:]
    if tail.size == 0:
        raise ValueError(
            f"Q-statistic needs at least one non-principal eigenvalue "
            f"(D={D}, p={p}). Reduce p."
        )
    # Floating point can make very small eigenvalues slightly negative.
    tail = np.clip(tail, 0.0, None)

    theta1 = float(np.sum(tail))
    theta2 = float(np.sum(tail ** 2))
    theta3 = float(np.sum(tail ** 3))
    if theta1 <= 0.0 or theta2 <= 0.0:
        # Degenerate case: the residual subspace carries no variance at all.
        return 0.0

    h0 = 1.0 - (2.0 * theta1 * theta3) / (3.0 * theta2 ** 2)
    # Guard against division by a vanishing h0 (can happen for near-isotropic
    # spectra). Falls back to the first-order Jackson expression.
    if abs(h0) < 1e-12:
        h0 = 1.0
    c_alpha = float(stats.norm.ppf(1.0 - alpha))

    term = (c_alpha * np.sqrt(2.0 * theta2 * h0 ** 2) / theta1) \
        + 1.0 + (theta2 * h0 * (h0 - 1.0)) / (theta1 ** 2)
    term = max(term, 1e-12)  # numerical safety before the fractional power
    return float(theta1 * term ** (1.0 / h0))


@dataclass
class ResidualProjector:
    """Fitted PCA model used to project windows and to score their SPE.

    Attributes
    ----------
    mean_ : (D,) ndarray
        Column mean of the reference data used to centralise windows.
    U_ : (D, p) ndarray
        Principal-component basis (orthonormal columns).
    eigenvalues_ : (D,) ndarray
        Eigenvalues of the reference covariance, descending.
    q_alpha_ : float
        Q-statistic threshold for this reference at significance ``alpha``.
    p_ : int
        Number of retained principal components.
    alpha_ : float
        Significance level.
    """

    p: int
    alpha: float = 0.001
    mean_: np.ndarray | None = None
    U_: np.ndarray | None = None
    eigenvalues_: np.ndarray | None = None
    q_alpha_: float | None = None

    def fit(self, S: np.ndarray) -> "ResidualProjector":
        """Fit on a reference window S of shape (n, D)."""
        S = np.asarray(S, dtype=np.float64)
        if S.ndim != 2:
            raise ValueError("S must be a 2-D matrix (n_samples x n_features)")
        n, D = S.shape
        if not 1 <= self.p < D:
            raise ValueError(f"p must satisfy 1 <= p < D (p={self.p}, D={D})")
        if n < 2:
            raise ValueError("Need at least 2 samples to fit a covariance matrix")

        # Centralise exactly as the paper assumes ("assume S has been
        # centralised"). The mean is stored so that *future* windows are
        # centred consistently with the reference concept.
        self.mean_ = S.mean(axis=0)
        Xc = S - self.mean_

        # Sigma_S = (1/n) S^T S  is (D x D). For n >> D computing via SVD is
        # stable and fast; we use the covariance form here for clarity.
        sigma = (Xc.T @ Xc) / n                  # (D x D)
        # eigh is symmetric -> real eigenvalues/vectors, ascending order.
        eigvals, eigvecs = np.linalg.eigh(sigma)
        order = np.argsort(eigvals)[::-1]        # descending
        eigvals = np.clip(eigvals[order], 0.0, None)
        eigvecs = eigvecs[:, order]

        self.eigenvalues_ = eigvals
        self.U_ = eigvecs[:, :self.p]             # (D x p)
        self.q_alpha_ = q_statistic_threshold(eigvals, self.p, self.alpha)
        return self

    def transform_spe(self, X: np.ndarray) -> float:
        """SPE of window X under this fitted reference, using the same centering."""
        if self.U_ is None or self.mean_ is None:
            raise RuntimeError("ResidualProjector must be fitted before use")
        Xc = np.asarray(X, dtype=np.float64) - self.mean_
        return spe(Xc, self.U_)

    def per_sample_spe(self, X: np.ndarray) -> np.ndarray:
        """Per-sample SPE, shape (m,). Useful for inspecting individual rows."""
        if self.U_ is None or self.mean_ is None:
            raise RuntimeError("ResidualProjector must be fitted before use")
        Xc = np.asarray(X, dtype=np.float64) - self.mean_
        residual = project_residual(Xc, self.U_)
        return np.sum(residual * residual, axis=1)

    def window_statistic(self, X: np.ndarray, aggregation: str = "anomaly_fraction") -> float:
        """Aggregate a window into the paper's "anomalous quantity".

        The paper compares "the anomalous quantity obtained by the residual
        projection method in the current window to the previous one". The
        Q-statistic already defines what "anomalous" means for a *single*
        sample: ``SPE_i > Q_alpha``. The natural window-level quantity is
        therefore the proportion of samples in the window that are anomalous:

            Q(window) = (1/m) * #{ i : SPE_i > Q_alpha }      in [0, 1]

        This is scale-free, directly comparable between windows of different
        sizes, and has a clear meaning: a window drawn from the reference
        concept has Q ~= alpha (by construction of Q_alpha), while a window
        from a different concept has Q >> alpha.

        Alternatives are provided for the diagnostic notebook:
        ``mean``/``median``/``p75``/``trimmed_mean`` aggregate the raw SPE
        values instead. They are *not* comparable to ``Q_alpha`` (which is a
        per-sample threshold), so they are only meaningful with the relative
        test alone.
        """
        per = self.per_sample_spe(X)
        if per.size == 0:
            return 0.0
        if aggregation == "anomaly_fraction":
            return float(np.mean(per > float(self.q_alpha_)))
        if aggregation == "anomaly_count":
            return float(np.sum(per > float(self.q_alpha_)))
        if aggregation == "mean":
            return float(np.mean(per))
        if aggregation == "median":
            return float(np.median(per))
        if aggregation == "p75":
            return float(np.percentile(per, 75))
        if aggregation == "trimmed_mean":
            k = int(0.2 * per.size)
            ordered = np.sort(per)
            trimmed = ordered[k:per.size - k] if per.size - 2 * k > 0 else ordered
            return float(np.mean(trimmed))
        raise ValueError(f"Unknown aggregation: {aggregation!r}")
