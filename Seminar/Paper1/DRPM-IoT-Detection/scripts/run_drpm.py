"""
Run DRPM drift detection on its own, without the CNN.

Useful for studying the detector in isolation: it builds the simulated stream,
runs DRPM, scores the result against the known drift positions, and can plot
the anomaly quantity over the stream.

Usage
-----
    python scripts/run_drpm.py
    python scripts/run_drpm.py --plot
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.config import load_config  # noqa: E402
from src.pipeline import Pipeline  # noqa: E402
from src.drpm import DRPM  # noqa: E402
from src.evaluation import drift_metrics  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true",
                        help="Also write an anomaly-quantity plot")
    parser.add_argument("--tolerance", type=int, default=600,
                        help="Matching tolerance in samples (default 600)")
    args = parser.parse_args()

    cfg = load_config()
    try:
        pipeline = Pipeline(cfg)
    except FileNotFoundError as exc:
        print(f"[error] {exc}", file=sys.stderr)
        return 1

    test_stream, _ = pipeline.build_streams()
    X = pipeline.preprocessor.transform(test_stream.frame).astype(np.float64)

    print(f"Stream      : {test_stream.length:,} rows, "
          f"{len(test_stream.concept_bounds)} concepts")
    print(f"Concepts    : {test_stream.concept_names}")
    print(f"True drifts : {test_stream.drift_positions}")
    print(f"Reuse       : {test_stream.reuse_report()}")
    print()

    params = dict(cfg["drpm"])
    print("DRPM parameters:", json.dumps(params))
    detector = DRPM(**params)
    detector.run(X)
    detected = detector.detected_positions()

    metrics = drift_metrics(test_stream.drift_positions, detected,
                            tolerance=args.tolerance)
    print(f"\nDetected    : {detected}")
    print(f"TP={metrics['tp']}  FP={metrics['fp']}  FN={metrics['fn']}")
    print(f"Precision={metrics['precision']:.3f}  "
          f"Recall={metrics['recall']:.3f}  F1={metrics['f1']:.3f}")
    if metrics["delays"]:
        print(f"Delays      : {metrics['delays']}  "
              f"(average {metrics['average_delay']:.0f} samples)")

    # Per-drift detail.
    print("\nPer drift:")
    matched = {m[0]: m for m in metrics["matches"]}
    for true_pos in test_stream.drift_positions:
        if true_pos in matched:
            _, det, delay = matched[true_pos]
            print(f"  {true_pos:6d} -> detected at {det:6d}  (+{delay})")
        else:
            print(f"  {true_pos:6d} -> MISSED")

    out_dir = ROOT / "outputs" / "metrics"
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "parameters": params,
        "true_drifts": test_stream.drift_positions,
        "detected_drifts": detected,
        "metrics": {k: v for k, v in metrics.items() if k != "matches"},
        "matches": metrics["matches"],
        "trace": [
            {"position": t.window_start, "q1": t.q1, "q2": t.q2,
             "q_alpha": t.q_alpha, "is_drift": t.is_drift}
            for t in detector.trace
        ],
    }
    path = out_dir / "drpm_only.json"
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"\nWrote {path}")

    if args.plot:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(11, 4))
        pos = [t.window_start for t in detector.trace]
        q2 = [t.q2 for t in detector.trace]
        ax.plot(pos, q2, color="#4C72B0", linewidth=1.2,
                label="Q2 (anomaly fraction of W2)")
        for i, d in enumerate(test_stream.drift_positions):
            ax.axvline(d, color="#C44E52", linestyle="--", linewidth=1.4,
                       label="True drift" if i == 0 else None)
        for i, d in enumerate(detected):
            ax.axvline(d, color="#55A868", linestyle=":", linewidth=1.6,
                       label="DRPM detected" if i == 0 else None)
        ax.axhline(params["anomaly_threshold"], color="#888", linewidth=1,
                   linestyle="-.", label="anomaly_threshold")
        ax.set_xlabel("Stream position (samples)")
        ax.set_ylabel("Anomalous fraction")
        ax.set_title("DRPM anomaly quantity over the simulated drift stream")
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        out = ROOT / "outputs" / "graphs" / "07_drpm_anomaly_quantity.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out, dpi=150, bbox_inches="tight")
        plt.close(fig)
        print(f"Wrote {out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
