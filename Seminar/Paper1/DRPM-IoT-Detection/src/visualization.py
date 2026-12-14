"""
Plots for the report. All plots are written to outputs/graphs/ as PNG.

Required plots (PROMPT section 9):
  1. class distribution
  2. concept drift timeline (actual vs detected)
  3. CNN training/validation loss
  4. accuracy comparison between the two experiments
  5. confusion matrix
Plus a rolling-accuracy plot, which makes the drift effect visible directly.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # headless backend: safe on Windows without a display
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

__all__ = [
    "plot_class_distribution",
    "plot_drift_timeline",
    "plot_training_curves",
    "plot_accuracy_comparison",
    "plot_confusion_matrix",
    "plot_rolling_accuracy",
]

# A small, colour-blind-safe palette used consistently across figures.
PALETTE = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B3"]


def _save(fig, path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  [plot] {path}")
    return path


def plot_class_distribution(counts: dict[str, int], path: str | Path,
                            title: str = "Bot-IoT 5% subset: selected records") -> Path:
    fig, ax = plt.subplots(figsize=(7, 4))
    names = list(counts.keys())
    values = [counts[n] for n in names]
    bars = ax.bar(names, values, color=PALETTE[:len(names)])
    ax.set_ylabel("Records")
    ax.set_title(title)
    ax.grid(axis="y", alpha=0.3)
    for bar, v in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, v, f"{v:,}",
                ha="center", va="bottom", fontsize=9)
    return _save(fig, path)


def plot_drift_timeline(true_positions: list[int], detected_positions: list[int],
                        length: int, path: str | Path,
                        concept_names: list[str] | None = None,
                        bounds: list[tuple[int, int]] | None = None) -> Path:
    """Plot true vs detected drift positions along the stream."""
    fig, ax = plt.subplots(figsize=(11, 3.2))
    # Concept segments as alternating background bands.
    if bounds:
        for i, (start, end) in enumerate(bounds):
            ax.axvspan(start, end, color=PALETTE[i % len(PALETTE)], alpha=0.10,
                       zorder=0)
            label = concept_names[i] if concept_names else f"C{i + 1}"
            ax.text((start + end) / 2, 1.02, label.replace("_", "\n"),
                    ha="center", va="bottom", fontsize=7, color="#333")
    for i, t in enumerate(true_positions):
        ax.axvline(t, color="#C44E52", linestyle="--", linewidth=1.6,
                   label="True drift" if i == 0 else None, zorder=2)
    if detected_positions:
        ax.scatter(detected_positions, [0.5] * len(detected_positions),
                   marker="*", s=220, color="#55A868", edgecolor="#1f4f2f",
                   zorder=3, label="DRPM detected")
    ax.set_xlim(0, length)
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ax.set_xlabel("Stream position (samples)")
    ax.set_title("Simulated concept drift: true vs DRPM-detected positions")
    ax.legend(loc="upper right", fontsize=8)
    return _save(fig, path)


def plot_training_curves(histories: dict[str, dict], path: str | Path) -> Path:
    """Training/validation loss for one or more training runs."""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for i, (label, hist) in enumerate(histories.items()):
        color = PALETTE[i % len(PALETTE)]
        epochs = np.arange(1, len(hist["train_loss"]) + 1)
        ax.plot(epochs, hist["train_loss"], color=color, linewidth=1.8,
                label=f"{label} - train")
        if hist.get("val_loss"):
            ax.plot(epochs, hist["val_loss"], color=color, linestyle="--",
                    linewidth=1.5, label=f"{label} - validation")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("Cross-entropy loss")
    ax.set_title("CNN training and validation loss")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8)
    return _save(fig, path)


def plot_accuracy_comparison(exp_a: dict, exp_b: dict, path: str | Path) -> Path:
    """Bar chart comparing Experiment A and B overall."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    labels = ["Accuracy", "F1 (macro)", "F1 (weighted)"]
    keys = ["accuracy", "f1_macro", "f1_weighted"]
    x = np.arange(len(labels))
    width = 0.36
    a_vals = [exp_a[k] for k in keys]
    b_vals = [exp_b[k] for k in keys]
    bars_a = ax.bar(x - width / 2, a_vals, width, label="A: no adaptation",
                    color=PALETTE[3])
    bars_b = ax.bar(x + width / 2, b_vals, width, label="B: DRPM adaptation",
                    color=PALETTE[2])
    for bars in (bars_a, bars_b):
        for bar in bars:
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                    f"{bar.get_height():.3f}", ha="center", va="bottom",
                    fontsize=8)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Score")
    ax.set_title("Classification quality: no adaptation vs DRPM adaptation")
    ax.grid(axis="y", alpha=0.3)
    ax.legend(fontsize=9)
    return _save(fig, path)


def plot_confusion_matrix(cm: np.ndarray, class_names: list[str],
                          path: str | Path, title: str = "Confusion matrix",
                          normalize: bool = False) -> Path:
    """Confusion matrix, optionally row-normalised (true-class recall)."""
    cm = np.asarray(cm, dtype=float)
    shown = cm / cm.sum(axis=1, keepdims=True) if normalize else cm
    fig, ax = plt.subplots(figsize=(6, 5))
    im = ax.imshow(shown, cmap="Blues")
    ax.set_xticks(range(len(class_names)))
    ax.set_yticks(range(len(class_names)))
    ax.set_xticklabels(class_names, rotation=30, ha="right")
    ax.set_yticklabels(class_names)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("True")
    ax.set_title(title)
    fmt = "{:.2f}" if normalize else "{:,}"
    threshold = shown.max() / 2 if shown.size and shown.max() else 0
    for i in range(shown.shape[0]):
        for j in range(shown.shape[1]):
            ax.text(j, i, fmt.format(shown[i, j]), ha="center", va="center",
                    color="white" if shown[i, j] > threshold else "black",
                    fontsize=9)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    return _save(fig, path)


def plot_rolling_accuracy(y_true: np.ndarray, preds: dict[str, np.ndarray],
                          window: int, path: str | Path,
                          bound_positions: list[int] | None = None) -> Path:
    """Rolling accuracy over the stream for both experiments."""
    fig, ax = plt.subplots(figsize=(11, 4.5))
    correct_base = (y_true == preds["A"]).astype(float)
    correct_adapt = (y_true == preds["B"]).astype(float)
    # Cumulative rolling mean of correctness.
    series_a = np.convolve(correct_base, np.ones(window) / window, mode="valid")
    series_b = np.convolve(correct_adapt, np.ones(window) / window, mode="valid")
    x = np.arange(len(series_a)) + window // 2
    ax.plot(x, series_a, color=PALETTE[3], linewidth=1.7, label="A: no adaptation")
    ax.plot(x, series_b, color=PALETTE[2], linewidth=1.7, label="B: DRPM adaptation")
    for i, b in enumerate(bound_positions or []):
        ax.axvline(b, color="#888", linestyle=":", linewidth=1.2,
                   label="True drift" if i == 0 else None)
    ax.set_ylim(0, 1.02)
    ax.set_xlabel("Stream position (samples)")
    ax.set_ylabel(f"Rolling accuracy (window={window})")
    ax.set_title("Rolling accuracy across the simulated drift stream")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=9)
    return _save(fig, path)
