"""
DRPM-IoT-Detection - single entry point.

Runs the complete pipeline:
  dataset -> preprocessing -> concept drift simulation -> DRPM detection
          -> CNN classification -> retraining -> evaluation -> plots

Prerequisites (only needed once):
    python scripts/download_dataset.py
    python scripts/prepare_dataset.py

Then:
    python main.py
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _has_processed_data() -> bool:
    processed = ROOT / "data" / "processed"
    return all((processed / name).exists() for name in
               ("train_pool.csv", "stream_pool.csv",
                "preprocessing_config.json"))


def _has_raw_data() -> bool:
    raw = ROOT / "data" / "raw"
    return any(p.suffix == ".csv" and p.stat().st_size > 1_000_000
               for p in raw.glob("*.csv"))


def main() -> int:
    if not _has_processed_data():
        if not _has_raw_data():
            print("No raw dataset found.")
            print("Run:  python scripts/download_dataset.py")
            print("Then: python scripts/prepare_dataset.py")
            return 1
        print("Processed data missing - running scripts/prepare_dataset.py")
        code = subprocess.call([sys.executable,
                                str(ROOT / "scripts" / "prepare_dataset.py")])
        if code != 0:
            return code

    # Delegate to the experiment runner so there is one implementation of the
    # pipeline rather than two that can drift apart.
    return subprocess.call([sys.executable,
                            str(ROOT / "scripts" / "run_experiments.py")])


if __name__ == "__main__":
    raise SystemExit(main())
