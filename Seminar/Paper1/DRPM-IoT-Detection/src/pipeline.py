"""
The end-to-end pipeline, shared by main.py and scripts/run_experiments.py.

Pipeline
--------
Dataset -> Preprocessing -> Concept drift simulation -> DRPM drift detection
        -> CNN classification -> Retraining after drift -> Evaluation

Everything is driven by configs/config.yaml and the cached files written by
scripts/prepare_dataset.py.
"""
from __future__ import annotations

import copy
import json
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from .concept_builder import ConceptSpec, StreamBundle, build_stream
from .data_loader import CLASSES
from .drpm import DRPM
from .evaluation import (
    classification_metrics,
    drift_metrics,
    per_concept_accuracy,
)
from .preprocessing import CLASS_TO_IDX, Preprocessor
from .retraining import RetrainManager
from .trainer import Trainer, TrainHistory, train_model

__all__ = ["Pipeline", "PipelineResult"]

TOLERANCE = 600  # samples after a true drift within which a detection counts


@dataclass
class PipelineResult:
    """Everything the report needs, in a JSON-serialisable form."""

    drift: dict
    exp_a: dict
    exp_b: dict
    concept_bounds: list[tuple[int, int]]
    concept_names: list[str]
    true_drifts: list[int]
    detected_drifts: list[int]
    dataset_summary: dict
    stream_summary: dict
    predictions: dict[str, np.ndarray]
    labels: np.ndarray
    history_initial: TrainHistory
    history_retrain: list[TrainHistory]

    def to_json(self) -> dict:
        return {
            "drift_detection": self.drift,
            "experiment_a_no_adaptation": self.exp_a,
            "experiment_b_drpm_adaptation": self.exp_b,
            "concept_bounds": self.concept_bounds,
            "concept_names": self.concept_names,
            "true_drift_positions": self.true_drifts,
            "detected_drift_positions": self.detected_drifts,
            "dataset": self.dataset_summary,
            "stream": self.stream_summary,
            "training_history_initial": self.history_initial.to_dict(),
            "retrain_histories": [h.to_dict() for h in self.history_retrain],
        }


class Pipeline:
    """Loads cached data and runs the two comparison experiments."""

    def __init__(self, cfg: dict, verbose: bool = True) -> None:
        self.cfg = cfg
        self.verbose = verbose
        self.root = Path(cfg["_project_root"])
        self.processed = Path(cfg["data"]["processed_dir"])
        self._load_data()

    # ------------------------------------------------------------------ #
    def _log(self, msg: str) -> None:
        if self.verbose:
            print(msg)

    def _load_data(self) -> None:
        train_csv = self.processed / "train_pool.csv"
        stream_csv = self.processed / "stream_pool.csv"
        config_json = self.processed / "preprocessing_config.json"
        summary_json = self.processed / "dataset_summary.json"
        for path in (train_csv, stream_csv, config_json):
            if not path.exists():
                raise FileNotFoundError(
                    f"Missing {path}. Run `python scripts/prepare_dataset.py` first."
                )
        self.train_pool = pd.read_csv(train_csv)
        self.stream_pool = pd.read_csv(stream_csv)
        pre_cfg = json.loads(config_json.read_text(encoding="utf-8"))
        self.dataset_summary = (json.loads(summary_json.read_text(encoding="utf-8"))
                                if summary_json.exists() else {})

        self.features: list[str] = pre_cfg["features"]
        self.preprocessor = Preprocessor(
            features=self.features,
            log_transform=bool(pre_cfg.get("log_transform", True)))
        # Restore the scaler fitted during preparation so the transform is
        # identical to the one used to build the cached CSVs.
        from sklearn.preprocessing import StandardScaler

        scaler = StandardScaler()
        scaler.mean_ = np.asarray(pre_cfg["scaler_mean"], dtype=np.float64)
        scaler.scale_ = np.asarray(pre_cfg["scaler_scale"], dtype=np.float64)
        scaler.var_ = scaler.scale_ ** 2
        scaler.n_features_in_ = len(self.features)
        self.preprocessor.scaler = scaler

    # ------------------------------------------------------------------ #
    def build_streams(self) -> tuple[StreamBundle, StreamBundle]:
        """Build the test stream (stream pool) and the parallel train stream.

        The train stream plays the role of "labelled data that arrives for the
        new concept" and is disjoint from the test stream.
        """
        specs = [ConceptSpec(s["name"], s["weights"],
                             int(self.cfg["concepts"]["size"]))
                 for s in self.cfg["concepts"]["specs"]]
        seed = int(self.cfg["seed"])
        # Distinct seeds so the two streams do not draw identical rows; the
        # pools are already disjoint, so this only controls ordering.
        test_stream = build_stream(self.stream_pool, specs,
                                   features=self.features, seed=seed)
        train_stream = build_stream(self.train_pool, specs,
                                    features=self.features, seed=seed + 1)
        return test_stream, train_stream

    # ------------------------------------------------------------------ #
    def run(self) -> PipelineResult:
        t0 = time.time()
        cfg = self.cfg
        seed = int(cfg["seed"])

        self._log("[1/6] Building simulated drift streams")
        test_stream, train_stream = self.build_streams()
        X_test_df = test_stream.frame
        y_test = X_test_df["category"].map(CLASS_TO_IDX).to_numpy()
        X_test = self.preprocessor.transform(X_test_df).astype(np.float64)
        X_train_stream = self.preprocessor.transform(train_stream.frame).astype(
            np.float64)
        y_train_stream = train_stream.frame["category"].map(
            CLASS_TO_IDX).to_numpy()
        X_initial = self.preprocessor.transform(self.train_pool).astype(np.float64)
        y_initial = self.train_pool["category"].map(CLASS_TO_IDX).to_numpy()

        self._log(f"      test stream : {test_stream.length:,} rows, "
                  f"{len(test_stream.concept_bounds)} concepts, "
                  f"true drifts at {test_stream.drift_positions}")
        self._log(f"      reuse       : {test_stream.reuse_report()}")

        # ------------------------------------------------------------------
        self._log("[2/6] Running DRPM drift detection (label-free)")
        drpm = DRPM(
            sigma=int(cfg["drpm"]["sigma"]),
            gamma=int(cfg["drpm"]["gamma"]),
            step=int(cfg["drpm"]["step"]),
            p=int(cfg["drpm"]["p"]),
            alpha=float(cfg["drpm"]["alpha"]),
            rel_threshold=float(cfg["drpm"]["rel_threshold"]),
            anomaly_threshold=float(cfg["drpm"]["anomaly_threshold"]),
        )
        drpm.run(X_test)
        detected = drpm.detected_positions()
        drift_stats = drift_metrics(test_stream.drift_positions, detected,
                                    tolerance=TOLERANCE)
        delay_txt = (f" avg_delay={drift_stats['average_delay']:.0f}"
                     if drift_stats["delays"] else "")
        self._log(f"      detected at {detected}")
        self._log(f"      TP={drift_stats['tp']} FP={drift_stats['fp']} "
                  f"FN={drift_stats['fn']}{delay_txt}")

        # ------------------------------------------------------------------
        self._log("[3/6] Training the initial CNN on the first concept")
        # The initial model is trained ONLY on train-stream records, which are
        # disjoint from the test stream. That keeps Experiment A honest even
        # when a drift is missed (a missed drift cannot help the model).
        bounds = train_stream.concept_bounds
        first_start, first_end = bounds[0]
        init_X = X_train_stream[first_start:first_end]
        init_y = y_train_stream[first_start:first_end]

        # Internal validation split for the loss curves (training data only).
        rng = np.random.default_rng(seed)
        perm = rng.permutation(len(init_X))
        n_val = int(0.2 * len(init_X))
        val_idx, tr_idx = perm[:n_val], perm[n_val:]
        trainer, history = train_model(
            init_X[tr_idx], init_y[tr_idx],
            init_X[val_idx], init_y[val_idx],
            cfg["cnn"], seed=seed)
        self._log(f"      initial training on {len(tr_idx)} rows "
                  f"(concept {train_stream.concept_names[0]})")

        # ------------------------------------------------------------------
        self._log("[4/6] Experiment A: evaluate the un-adapted model")
        pred_a = trainer.predict(X_test)
        metrics_a = classification_metrics(y_test, pred_a, CLASSES)
        acc_a = per_concept_accuracy(y_test, pred_a, test_stream.concept_bounds,
                                     test_stream.concept_names)
        self._log(f"      accuracy={metrics_a['accuracy']:.4f} "
                  f"f1_macro={metrics_a['f1_macro']:.4f}")
        for row in acc_a:
            self._log(f"        {row['concept']:20s} acc={row['accuracy']:.3f}")

        # ------------------------------------------------------------------
        self._log("[5/6] Experiment B: retrain after each DRPM-reported drift")
        manager = RetrainManager(
            base_trainer=trainer,
            X_train_stream=X_train_stream,
            y_train_stream=y_train_stream,
            test_concept_bounds=test_stream.concept_bounds,
            concept_names=test_stream.concept_names,
            retrain_epochs=int(cfg["experiments"]["retrain_epochs"]),
            max_samples=int(cfg["experiments"]["retrain_max_samples"]),
            seed=seed,
        )
        pred_b = self._simulate_adaptation(manager, X_test, detected)
        metrics_b = classification_metrics(y_test, pred_b, CLASSES)
        acc_b = per_concept_accuracy(y_test, pred_b, test_stream.concept_bounds,
                                     test_stream.concept_names)
        self._log(f"      accuracy={metrics_b['accuracy']:.4f} "
                  f"f1_macro={metrics_b['f1_macro']:.4f}")
        for row in acc_b:
            self._log(f"        {row['concept']:20s} acc={row['accuracy']:.3f}")

        metrics_a["per_concept"] = acc_a
        metrics_b["per_concept"] = acc_b

        # Persist both models so the report can reproduce predictions without
        # retraining. The adapted model is the final state of the retrain
        # manager; the initial model is the untouched Experiment A model.
        models_dir = self.root / "outputs" / "models"
        models_dir.mkdir(parents=True, exist_ok=True)
        trainer.save(models_dir / "cnn_experiment_a_initial.pt")
        manager.trainer.save(models_dir / "cnn_experiment_b_adapted.pt")
        self._log(f"      models saved to {models_dir}")

        # ------------------------------------------------------------------
        self._log(f"[6/6] Done in {time.time() - t0:.1f}s")
        stream_summary = {
            "length": test_stream.length,
            "concept_bounds": test_stream.concept_bounds,
            "concept_names": test_stream.concept_names,
            "realized_mix": test_stream.realized_mix,
            "reused_records": test_stream.reused_records,
            "reuse_report": test_stream.reuse_report(),
        }
        return PipelineResult(
            drift=drift_stats,
            exp_a=metrics_a,
            exp_b=metrics_b,
            concept_bounds=test_stream.concept_bounds,
            concept_names=test_stream.concept_names,
            true_drifts=test_stream.drift_positions,
            detected_drifts=detected,
            dataset_summary=self.dataset_summary,
            stream_summary=stream_summary,
            predictions={"A": pred_a, "B": pred_b},
            labels=y_test,
            history_initial=history,
            history_retrain=list(manager.histories),
        )

    # ------------------------------------------------------------------ #
    def _simulate_adaptation(
        self,
        manager: RetrainManager,
        X_test: np.ndarray,
        detected: list[int],
    ) -> np.ndarray:
        """Produce Experiment B's predictions in stream order.

        This is the honest streaming evaluation: walk the stream once. When we
        reach a position where DRPM reported a drift, retrain on the
        corresponding concept of the *train* stream (never on test rows), then
        continue scoring. Predictions made before a retrain are kept as they
        were - a deployed detector cannot retroactively re-score the past, and
        pretending otherwise would overstate the benefit of adaptation.
        """
        pred = np.empty(len(X_test), dtype=np.int64)
        cursor = 0
        for pos in sorted(set(detected)) + [len(X_test)]:
            if pos > cursor:
                pred[cursor:pos] = manager.trainer.predict(X_test[cursor:pos])
            if pos < len(X_test):
                ci = manager.concept_for_position(pos)
                manager.retrain_on_concept(ci, pos)
            cursor = pos
        return pred
