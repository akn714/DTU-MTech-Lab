"""
Retraining strategy for Experiment B (DRPM-based adaptation).

How retraining data is obtained (and why it leaks nothing)
----------------------------------------------------------
The simulated stream has a known concept schedule *by construction*, but the
models are never told any of it. To retrain honestly we need labelled examples
of the new concept, and in a real deployment those would arrive labelled with
some delay. We model that delay by drawing retraining data from a **parallel
training stream**:

* The sample pool is split *per class* into ``train_pool`` (65%) and
  ``stream_pool`` (35%). They share no records.
* The test stream is built from ``stream_pool`` and is what we score.
* The train stream is built from ``train_pool`` using the *same* concept
  schedule and sizes.
* When DRPM fires at test-stream position ``k``, we find which concept contains
  ``k`` (by the known simulated boundary, used ONLY to select labelled training
  data - never to detect drift) and take that concept segment from the *train*
  stream.

So the retrained model always learns the new concept's distribution, but from
flows it has never been evaluated on. Drift *detection* remains label-free:
DRPM sees only the feature matrix.

Why this is a fair comparison
-----------------------------
Experiment A and Experiment B use:
  * the same initial training data and an identical initial model;
  * the same test stream and the same evaluation function;
  * the same architecture, optimiser and hyper-parameters.
The only difference is whether the model is retrained after a detected drift.
Because DRPM can produce false alarms and can miss drifts, Experiment B is
evaluated with whatever DRPM actually reports - not with the ground truth.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass, field

import numpy as np

from .trainer import Trainer, TrainHistory

__all__ = ["RetrainManager"]


@dataclass
class RetrainRecord:
    drift_position: int
    concept_index: int
    concept_name: str
    n_samples: int
    final_train_loss: float


class RetrainManager:
    """Owns a retrainable copy of the initial model.

    Parameters
    ----------
    base_trainer : Trainer
        Model trained on the initial concept. Deep-copied so Experiment A's
        model stays untouched.
    X_train_stream, y_train_stream : np.ndarray
        The parallel labelled stream (disjoint from the test stream).
    test_concept_bounds : list[tuple[int, int]]
        Boundaries of the *test* stream, used only to map a detected position
        to a concept index.
    concept_names : list[str]
    """

    def __init__(
        self,
        base_trainer: Trainer,
        X_train_stream: np.ndarray,
        y_train_stream: np.ndarray,
        test_concept_bounds: list[tuple[int, int]],
        concept_names: list[str],
        retrain_epochs: int = 15,
        max_samples: int = 3000,
        seed: int = 42,
    ) -> None:
        self.trainer = copy.deepcopy(base_trainer)
        self.X_train_stream = X_train_stream
        self.y_train_stream = y_train_stream
        self.bounds = test_concept_bounds
        self.concept_names = concept_names
        self.retrain_epochs = retrain_epochs
        self.max_samples = max_samples
        self.seed = seed
        self.records: list[RetrainRecord] = []
        self.histories: list[TrainHistory] = []

    # ------------------------------------------------------------------ #
    def concept_for_position(self, pos: int) -> int:
        """Which simulated concept contains test-stream position ``pos``."""
        for ci, (start, end) in enumerate(self.bounds):
            if start <= pos < end:
                return ci
        return len(self.bounds) - 1

    def name_of(self, concept_index: int) -> str:
        if 0 <= concept_index < len(self.concept_names):
            return self.concept_names[concept_index]
        return f"C{concept_index + 1}"

    # ------------------------------------------------------------------ #
    def retrain_on_concept(self, concept_index: int, drift_position: int,
                           concept_name: str | None = None) -> TrainHistory | None:
        """Retrain on the labelled records of ``concept_index`` (train stream)."""
        start, end = self.bounds[concept_index]
        seg_X = self.X_train_stream[start:end]
        seg_y = self.y_train_stream[start:end]
        if len(seg_X) == 0:
            return None

        rng = np.random.default_rng(self.seed + concept_index)
        if len(seg_X) > self.max_samples:
            idx = rng.choice(len(seg_X), size=self.max_samples, replace=False)
            seg_X, seg_y = seg_X[idx], seg_y[idx]

        name = concept_name or self.name_of(concept_index)
        print(f"    [retrain] drift @ {drift_position} -> concept "
              f"{concept_index} ({name}), {len(seg_X)} labelled rows")
        # Continue from the adapted weights rather than re-initialising: this
        # mirrors "retrain a classifier immediately" in the paper, where the
        # existing detector is adapted to the new concept.
        history = self.trainer.fit(seg_X, seg_y, epochs=self.retrain_epochs,
                                   seed=self.seed + concept_index)
        self.histories.append(history)
        self.records.append(RetrainRecord(
            drift_position=int(drift_position),
            concept_index=int(concept_index),
            concept_name=name,
            n_samples=int(len(seg_X)),
            final_train_loss=float(history.train_loss[-1]),
        ))
        return history
