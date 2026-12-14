"""
Evaluation metrics for both experiments.

Two separate evaluation problems, kept separate on purpose:

1. **Drift detection** (DRPM vs. the known simulated drift positions).
   Matched with a tolerance window: a detected position counts as a true
   positive if it falls within ``tolerance`` samples at-or-after a true drift
   point. This mirrors the paper's treatment (a drift found *late* is still
   found; the lateness is reported as Delay). Anything unmatched is a false
   positive; any true drift with no match is a false negative (a "miss").

2. **Classification** (CNN on the test stream).
   Accuracy / precision / recall / F1 (macro and weighted) and the confusion
   matrix. Reported overall and per concept segment.
"""
from __future__ import annotations

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_recall_fscore_support,
)

__all__ = [
    "match_drifts",
    "drift_metrics",
    "classification_metrics",
    "per_concept_accuracy",
]


def match_drifts(true_positions: list[int], detected_positions: list[int],
                 tolerance: int = 600) -> dict:
    """Greedy one-to-one matching of detected drifts to true drifts.

    A detection at ``d`` matches a true drift at ``t`` if ``t <= d <= t + tolerance``
    (a drift can only be detected at or after it happens).

    Returns
    -------
    dict with ``matches`` (list of (true, detected, delay)), ``tp``, ``fp``,
    ``fn``, ``delays`` and ``average_delay``.
    """
    true_sorted = sorted(true_positions)
    used = set()
    matches = []
    for t in true_sorted:
        candidates = [
            (i, d) for i, d in enumerate(detected_positions)
            if i not in used and t <= d <= t + tolerance
        ]
        if not candidates:
            continue
        i, d = min(candidates, key=lambda p: p[1])  # earliest acceptable hit
        used.add(i)
        matches.append((t, d, d - t))

    tp = len(matches)
    fp = len(detected_positions) - len(used)
    fn = len(true_sorted) - tp
    delays = [m[2] for m in matches]
    return {
        "matches": matches,
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "delays": delays,
        "average_delay": float(np.mean(delays)) if delays else float("nan"),
    }


def drift_metrics(true_positions: list[int], detected_positions: list[int],
                  tolerance: int = 600) -> dict:
    """Precision / recall / F1 for drift detection."""
    m = match_drifts(true_positions, detected_positions, tolerance)
    tp, fp, fn = m["tp"], m["fp"], m["fn"]
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * precision * recall / (precision + recall)
          if (precision + recall) else 0.0)
    return {
        **m,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "tolerance": tolerance,
        "n_true": len(true_positions),
        "n_detected": len(detected_positions),
    }


def classification_metrics(y_true: np.ndarray, y_pred: np.ndarray,
                           class_names: list[str]) -> dict:
    """Full classification report as plain Python types (JSON friendly)."""
    labels = list(range(len(class_names)))
    precision, recall, f1, support = precision_recall_fscore_support(
        y_true, y_pred, labels=labels, zero_division=0)
    cm = confusion_matrix(y_true, y_pred, labels=labels)
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "f1_macro": float(f1_score(y_true, y_pred, average="macro",
                                   zero_division=0)),
        "f1_weighted": float(f1_score(y_true, y_pred, average="weighted",
                                      zero_division=0)),
        "per_class": {
            name: {
                "precision": float(precision[i]),
                "recall": float(recall[i]),
                "f1": float(f1[i]),
                "support": int(support[i]),
            }
            for i, name in enumerate(class_names)
        },
        "confusion_matrix": cm.astype(int).tolist(),
        "class_names": class_names,
        "n_samples": int(len(y_true)),
    }


def per_concept_accuracy(y_true: np.ndarray, y_pred: np.ndarray,
                         bounds: list[tuple[int, int]],
                         names: list[str]) -> list[dict]:
    """Accuracy of each concept segment, in stream order.

    This is the granularity the paper reports in its Tables V/VI, and it is what
    makes the effect of missed drifts visible.
    """
    out = []
    for (start, end), name in zip(bounds, names):
        yt, yp = y_true[start:end], y_pred[start:end]
        out.append({
            "concept": name,
            "start": int(start),
            "end": int(end),
            "n": int(len(yt)),
            "accuracy": float((yt == yp).mean()) if len(yt) else float("nan"),
        })
    return out
