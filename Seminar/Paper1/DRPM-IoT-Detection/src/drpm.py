"""
Dynamic Residual Projection Method (DRPM) - paper Algorithm 1.

Two windows
-----------
* ``W1`` - the *concept window*, capacity ``sigma``. It defines the current
  reference concept. Its PCA basis ``U`` and Q-statistic threshold ``Q_alpha``
  are what new data is compared against.
* ``W2`` - the *fixed comparison window*, size ``gamma`` (sliding step
  ``step``). ``gamma < sigma`` always.

Algorithm (following the paper's Algorithm 1)
---------------------------------------------
1. Initialise ``W1`` with the first ``gamma`` samples. Fit PCA on ``W1``, store
   ``U``, ``Q_alpha`` and the reference anomaly quantity ``Q1``.
2. Take the next ``step`` samples as ``W2``. Project them onto the reference
   residual subspace and compute ``Q2``.
3. If ``Q2`` exceeds ``Q1`` by more than the drift threshold -> a concept drift
   is reported at the start of ``W2``. Set ``W1 = W2`` and re-fit.
4. Otherwise, append ``W2`` to ``W1`` (deduplicated). While ``|W1| < sigma``,
   keep sliding ``W2`` forward and repeating step 2-4.
5. When ``|W1|`` reaches ``sigma``, re-fit ``U``, ``Q_alpha``, ``Q1`` on the new
   ``W1`` and continue from the next sample.

A1. What is the "anomalous quantity"? The paper never writes the formula, only
    that Q1/Q2 come "from the residual projection method". The Q-statistic
    gives the per-sample definition of anomalous (``SPE > Q_alpha``), so the
    window-level quantity we use is the **fraction of anomalous samples**:

        Q(W) = (1/|W|) * #{ s in W : SPE(s) > Q_alpha }   in [0, 1]

    A window from the reference concept has Q ~= alpha by construction; a
    window from a different concept has Q much larger. This is scale-free, so
    windows of different sizes are directly comparable, and it is the only
    reading under which "Q2 larger than Q1" is meaningful when |W2| != |W1|.

A2. The drift predicate. The paper says a drift occurs when Q2 is "larger than
    Q1 than a threshold" without giving the threshold's form. We require both:
      * absolute: Q2 > anomaly_threshold (well above the ~alpha learning-rate
        of the reference; default 0.06), and
      * relative: Q2 > Q1 * (1 + rel_threshold)   (default rel_threshold=2.0).
    Both are configurable; the values used are reported in the README.

The detector never sees labels or the true drift positions.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .residual_projection import ResidualProjector

__all__ = ["DRPM", "DriftEvent", "WindowTrace"]


@dataclass
class DriftEvent:
    """A detected drift: the stream index where the deviating window starts."""

    position: int
    q1: float
    q2: float
    q_alpha: float


@dataclass
class WindowTrace:
    """Diagnostics for one evaluated comparison window (used for plotting)."""

    window_start: int
    window_end: int
    q2: float
    q1: float
    q_alpha: float
    is_drift: bool


@dataclass
class DRPM:
    """Dynamic Residual Projection Method drift detector.

    Parameters
    ----------
    sigma : int
        Capacity of the concept window W1.
    gamma : int
        Size of the initial / fixed comparison window W2.
    step : int
        Sliding step.
    p : int
        Number of retained principal components.
    alpha : float
        Q-statistic significance level.
    rel_threshold : float
        Relative increase in the anomaly statistic required to call a drift.
    aggregation : str
        How the window's anomaly quantity is aggregated from its per-sample
        SPE values. Defaults to "anomaly_fraction" (the paper's anomalous
        quantity). See ``ResidualProjector.window_statistic``.
    anomaly_threshold : float
        Minimum anomalous fraction for a window to count as a drift (A2).
    min_w1 : int | None
        Floor on W1 size before a drift can be declared. Guards against judging
        a reference built from only a handful of rows. Defaults to
        ``max(step, p + 2)`` - large enough for a meaningful PCA, small enough
        not to add artificial detection delay.
    """

    sigma: int = 400
    gamma: int = 300
    step: int = 100
    p: int = 5
    alpha: float = 0.01
    rel_threshold: float = 2.0
    aggregation: str = "anomaly_fraction"
    anomaly_threshold: float = 0.06
    min_w1: int | None = None

    events: list[DriftEvent] = field(default_factory=list, init=False)
    trace: list[WindowTrace] = field(default_factory=list, init=False)

    def __post_init__(self) -> None:
        if not self.gamma < self.sigma:
            raise ValueError(
                f"gamma ({self.gamma}) must be smaller than sigma ({self.sigma})"
            )
        if self.step < 1:
            raise ValueError("step must be >= 1")
        if self.min_w1 is None:
            # A reference must be at least as large as the comparison window
            # before it can judge one. Right after a detected drift W1 := W2,
            # which has only `step` rows - fitting a PCA on that and judging
            # the next window against it is unreliable (in-sample q1 comes out
            # artificially low and re-triggers immediately). Waiting until W1
            # has absorbed a full `gamma` avoids that.
            self.min_w1 = max(self.gamma, self.p + 2)

    def _reference_quantity(self, projector: ResidualProjector,
                            window: np.ndarray) -> float:
        """Q1 for a freshly fitted reference window.

        The Q-statistic is *calibrated* so that a sample drawn from the
        reference concept is anomalous with probability ``alpha``. Measuring
        the in-sample anomaly fraction therefore systematically *under*estimates
        Q1 (the threshold was fitted to these very samples), which makes the
        relative test ``Q2 > Q1 * (1 + rel)`` fire far too easily just after a
        re-fit. Flooring Q1 at the calibration level ``alpha`` corrects that,
        and is what the Q-statistic's own definition implies.
        """
        measured = self._aggregate(projector, window, self.aggregation)
        if self.aggregation == "anomaly_fraction":
            return max(measured, self.alpha)
        return measured

    # ------------------------------------------------------------------ #
    def _fit_reference(self, W1: np.ndarray) -> ResidualProjector:
        """Fit PCA + Q_alpha on W1 and return the projector."""
        return ResidualProjector(p=self.p, alpha=self.alpha).fit(W1)

    @staticmethod
    def _aggregate(projector: ResidualProjector, window: np.ndarray,
                   aggregation: str) -> float:
        """Anomaly quantity of a window under ``projector`` (assumption A1)."""
        if len(window) == 0:
            return 0.0
        return projector.window_statistic(window, aggregation=aggregation)

    # ------------------------------------------------------------------ #
    def run(self, X: np.ndarray) -> list[DriftEvent]:
        """Scan an ordered data matrix X (n_samples x n_features)."""
        X = np.asarray(X, dtype=np.float64)
        if X.ndim != 2:
            raise ValueError("X must be 2-D (n_samples x n_features)")
        n, D = X.shape
        if n < self.gamma + self.step:
            raise ValueError(
                f"Stream too short ({n} rows) for gamma={self.gamma}, "
                f"step={self.step}"
            )
        if not 1 <= self.p < D:
            raise ValueError(f"p must satisfy 1 <= p < D (p={self.p}, D={D})")

        self.events = []
        self.trace = []

        # Step 1: initial W1 = first `gamma` samples.
        w1_start = 0
        w1_end = self.gamma
        projector = self._fit_reference(X[w1_start:w1_end])
        q1 = self._reference_quantity(projector, X[w1_start:w1_end])
        q_alpha = float(projector.q_alpha_)

        pos = w1_end  # next unread stream index == start of the next W2

        while pos < n:
            # W2 has size `gamma` and slides forward by `step`, exactly as the
            # paper specifies ("the fixed window is W2 with size gamma ...
            # step is the sliding step"). Using a `step`-sized W2 would violate
            # gamma < sigma and make the comparison statistic far noisier.
            w2_end = min(pos + self.gamma, n)
            W2 = X[pos:w2_end]
            if len(W2) < max(2, self.gamma // 2):
                break
            q2 = self._aggregate(projector, W2, self.aggregation)

            # W1 spans the *currently held* reference window, which grows as
            # windows are absorbed, so its length is measured live here.
            strong_reference = (w1_end - w1_start) >= self.min_w1
            is_drift = (
                q2 > self.anomaly_threshold
                and q2 > q1 * (1.0 + self.rel_threshold)
                and strong_reference
            )

            self.trace.append(WindowTrace(
                window_start=pos, window_end=w2_end,
                q2=q2, q1=q1, q_alpha=q_alpha, is_drift=is_drift,
            ))

            if is_drift:
                # Step 3: drift found at the start of W2 -> W1 := W2, re-fit.
                self.events.append(DriftEvent(
                    position=pos, q1=q1, q2=q2, q_alpha=q_alpha))
                w1_start, w1_end = pos, w2_end
                projector = self._fit_reference(X[w1_start:w1_end])
                q1 = self._reference_quantity(projector, X[w1_start:w1_end])
                q_alpha = float(projector.q_alpha_)
                # Continue scanning immediately after the absorbed window.
                pos = w2_end
                continue

            # Step 4: no drift -> absorb W2 into W1 (W1 = W1 U W2), then slide
            # the comparison window forward by `step` (not by its full size).
            w1_end = w2_end
            pos = pos + self.step

            # Step 5: W1 reached its capacity (|W1| = sigma).
            #
            # The paper says to "re-fit Q_alpha, U, Q1" here. Re-fitting on the
            # *whole accumulated* window is wrong in practice: W1 has by now
            # absorbed the incoming concept, so a re-fit would blend old and
            # new data and make Q1 creep upwards without ever flagging the
            # change. Instead we slide the concept window: keep the most recent
            # `sigma` samples as the new reference and fit the PCA on those.
            # This is the "dynamic window" of the method's name and keeps the
            # reference representative of the current concept.
            if (w1_end - w1_start) >= self.sigma:
                w1_start = w1_end - self.sigma
                projector = self._fit_reference(X[w1_start:w1_end])
                q1 = self._reference_quantity(projector, X[w1_start:w1_end])
                q_alpha = float(projector.q_alpha_)

        return self.events

    # ------------------------------------------------------------------ #
    def detected_positions(self) -> list[int]:
        return [e.position for e in self.events]
