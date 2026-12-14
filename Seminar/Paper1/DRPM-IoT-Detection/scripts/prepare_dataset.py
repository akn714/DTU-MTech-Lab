"""
Phase 1/2: turn the raw 1.03 GB CSV into the small, cached datasets.

Steps
-----
1. Stream the raw CSV in chunks, keeping only the needed columns.
2. Build a bounded, per-class sample pool (default <= ~15.5k rows).
3. Split the pool per class into disjoint train (65%) and stream (35%) pools.
4. Clean inf/NaN, apply log1p and StandardScaler.
5. Save to data/processed/ and a small CSV to data/sample/.

Everything is cached: `python main.py` reuses these files instead of re-reading
the 1 GB raw CSV.

Usage
-----
    python scripts/prepare_dataset.py
    python scripts/prepare_dataset.py --force   # rebuild from raw
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

# Make `src` importable when run as a script from the project root.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.config import load_config, set_seed  # noqa: E402
from src.data_loader import (  # noqa: E402
    BOTIOT_FEATURES,
    CLASSES,
    DatasetNotFoundError,
    build_sample_pool,
    find_raw_csv,
)
from src.preprocessing import (  # noqa: E402
    CLASS_TO_IDX,
    Preprocessor,
    split_pools,
)

PROCESSED_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"
SAMPLE_DIR = Path(__file__).resolve().parent.parent / "data" / "sample"

POOL_CSV = PROCESSED_DIR / "sample_pool.csv"
TRAIN_CSV = PROCESSED_DIR / "train_pool.csv"
STREAM_CSV = PROCESSED_DIR / "stream_pool.csv"
CONFIG_JSON = PROCESSED_DIR / "preprocessing_config.json"
SUMMARY_JSON = PROCESSED_DIR / "dataset_summary.json"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--force", action="store_true",
                        help="Rebuild even if cached files exist")
    args = parser.parse_args()

    cfg = load_config()
    set_seed(cfg["seed"])

    if not args.force and all(p.exists() for p in (TRAIN_CSV, STREAM_CSV,
                                                   CONFIG_JSON)):
        print("[skip] Processed dataset already exists. Use --force to rebuild.")
        return 0

    try:
        raw_csv = find_raw_csv(cfg["data"]["raw_dir"])
    except DatasetNotFoundError as exc:
        print(f"[error] {exc}", file=sys.stderr)
        return 1

    print(f"[1/5] Streaming raw CSV: {raw_csv.name}")
    pool = build_sample_pool(
        raw_csv,
        per_class_per_chunk=int(cfg["data"]["per_class_per_chunk"]),
        chunk_size=int(cfg["data"]["csv_chunk_size"]),
        max_per_class=cfg["data"]["max_per_class"],
        max_per_stratum=cfg["data"].get("max_per_stratum"),
        seed=cfg["seed"],
    )
    print(f"      -> sample pool: {len(pool):,} rows")
    print("      class counts:", {c: int((pool.category == c).sum())
                                   for c in CLASSES})
    print("      stratum counts:",
          pool.groupby(["category", "subcategory"]).size().to_dict())

    counts = {c: int((pool.category == c).sum()) for c in CLASSES}
    missing = [c for c, n in counts.items() if n == 0]
    if missing:
        print(f"[error] Classes with no records: {missing}. Cannot continue.",
              file=sys.stderr)
        return 1

    print("[2/5] Splitting into disjoint train / stream pools (per class)")
    train_pool, stream_pool = split_pools(
        pool, train_fraction=float(cfg["preprocessing"]["train_fraction"]),
        seed=cfg["seed"])
    print(f"      train={len(train_pool):,}  stream={len(stream_pool):,}")

    print("[3/5] Fitting preprocessing (clean -> log1p -> StandardScaler)")
    features = cfg["preprocessing"]["features"]
    pre = Preprocessor(features=features,
                       log_transform=bool(cfg["preprocessing"]["log_transform"]))
    pre.fit(train_pool)

    # Encode labels once so every downstream step uses the same integer codes.
    for df in (pool, train_pool, stream_pool):
        df["label"] = df["category"].map(CLASS_TO_IDX).astype(int)

    print("[4/5] Writing processed datasets")
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)
    pool.to_csv(POOL_CSV, index=False)
    train_pool.to_csv(TRAIN_CSV, index=False)
    stream_pool.to_csv(STREAM_CSV, index=False)

    config_payload = pre.to_dict()
    config_payload.update({
        "class_to_index": CLASS_TO_IDX,
        "features_available_in_botiot": BOTIOT_FEATURES,
        "excluded_features": [f for f in BOTIOT_FEATURES if f not in features],
        "seed": cfg["seed"],
    })
    CONFIG_JSON.write_text(json.dumps(config_payload, indent=2), encoding="utf-8")

    # A tiny CSV for quick manual inspection / tests.
    sample = pool.groupby("category", group_keys=False).head(40)
    sample.to_csv(SAMPLE_DIR / "class_sample.csv", index=False)

    summary = {
        "raw_csv": str(raw_csv),
        "raw_rows_total": 3_668_522,  # measured once over the 5% subset
        "sample_pool_rows": int(len(pool)),
        "train_pool_rows": int(len(train_pool)),
        "stream_pool_rows": int(len(stream_pool)),
        "class_counts_pool": counts,
        "class_counts_train": {c: int((train_pool.category == c).sum())
                               for c in CLASSES},
        "class_counts_stream": {c: int((stream_pool.category == c).sum())
                                for c in CLASSES},
        "features": features,
        "log_transform": bool(cfg["preprocessing"]["log_transform"]),
        "train_fraction": float(cfg["preprocessing"]["train_fraction"]),
    }
    SUMMARY_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print("[5/5] Done.")
    print(f"      processed -> {PROCESSED_DIR}")
    print(f"      sample    -> {SAMPLE_DIR / 'class_sample.csv'}")
    print("\nClass distribution in the sample pool:")
    for c in CLASSES:
        n = counts[c]
        pct = 100.0 * n / len(pool)
        print(f"  {c:15s} {n:6d}  ({pct:5.2f}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
