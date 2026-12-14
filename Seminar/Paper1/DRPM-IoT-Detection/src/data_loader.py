"""
Efficient, chunked reading of the Bot-IoT CSV.

The raw 5% subset is ~1.03 GB / 3.67 million rows. We never load it whole.

Strategy
--------
1. Stream the CSV in chunks.
2. Keep only the columns we need (10 numeric features + `category`).
3. Drop duplicates *within* each chunk and cap how many rows we keep per class
   from each chunk. This is a bounded, single-pass reservoir:
   every chunk contributes at most `per_class_per_chunk` rows per class, so the
   sample pool is spread uniformly across the 3.6M-row file instead of all
   coming from the head of the file.
4. Concatenate the small per-class pools.

This keeps peak memory to a few hundred MB even on a 16 GB machine, and runs
in about a minute for the whole file.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

# The 10 features the paper uses (Section IV-B), in a fixed order.
BOTIOT_FEATURES: list[str] = [
    "seq",
    "stddev",
    "N_IN_Conn_P_SrcIP",
    "min",
    "state_number",
    "mean",
    "N_IN_Conn_P_DstIP",
    "drate",
    "srate",
    "max",
]

# Bot-IoT `category` -> the four classes we model.
CLASS_MAP: dict[str, str] = {
    "Normal": "Normal",
    "DoS": "DoS",
    "DDoS": "DDoS",
    "Reconnaissance": "Reconnaissance",
}
# `Theft` (79 rows in the 5% subset) is excluded: too sparse to model as a class.
CLASSES: list[str] = ["Normal", "DoS", "DDoS", "Reconnaissance"]

# Subcategories kept in the pool. These matter because there is strong
# *within-class* structure in Bot-IoT: DoS/TCP flows and DoS/UDP flows have
# very different feature distributions (e.g. state_number 3 vs 4, stddev 0 vs
# 1.58). Realistic concept drift in IoT traffic is largely a change in the
# *mix of attack variants*, not only a change in the attack-class mix, so the
# simulation needs access to subcategory labels.
SUBCATEGORIES_OF_INTEREST: dict[str, list[str]] = {
    "Normal": ["Normal"],
    "DoS": ["TCP", "UDP", "HTTP"],
    "DDoS": ["TCP", "UDP", "HTTP"],
    "Reconnaissance": ["Service_Scan", "OS_Fingerprint"],
}

# Column used to group records when building stratified concepts.
STRATUM_COL = "stratum"


def stratum_of(category: str, subcategory: str) -> str:
    """Stable identifier for a (category, subcategory) pair."""
    return f"{category}/{subcategory}"


class DatasetNotFoundError(FileNotFoundError):
    pass


def find_raw_csv(raw_dir: str | Path) -> Path:
    """Locate the downloaded raw CSV, with a helpful error if it is missing."""
    raw_dir = Path(raw_dir)
    candidates = sorted(raw_dir.glob("*.csv"))
    for path in candidates:
        if path.stat().st_size > 1_000_000:  # ignore stray tiny CSVs
            return path
    raise DatasetNotFoundError(
        f"No Bot-IoT CSV found in {raw_dir}. Run `python scripts/download_dataset.py` "
        "first, or place the 5% subset CSV there manually."
    )


def build_sample_pool(
    csv_path: str | Path,
    per_class_per_chunk: int = 400,
    chunk_size: int = 200_000,
    max_chunks: int | None = None,
    seed: int = 42,
    max_per_class: dict[str, int] | None = None,
    max_per_stratum: dict[str, int] | None = None,
) -> pd.DataFrame:
    """Stream the CSV and return a bounded, stratified sample pool.

    Parameters
    ----------
    per_class_per_chunk : int
        Maximum rows kept per class from each chunk. ``Normal`` has only 477
        rows in the whole file, so it is capped by availability, not by this.
    max_chunks : int | None
        Stop after this many chunks (useful for a fast dry run).
    max_per_class : dict | None
        Absolute per-class caps, applied after collection.
    max_per_stratum : dict | None
        Absolute per-(category/subcategory) caps. These override the per-class
        cap for the matching records, which is what lets the pool carry enough
        of each attack variant (e.g. both DoS/TCP and DoS/UDP) for the concept
        builder to resample them independently.

    Returns
    -------
    DataFrame with the feature columns, ``category`` and ``subcategory``.
    """
    csv_path = Path(csv_path)
    if not csv_path.exists():
        raise DatasetNotFoundError(f"Raw CSV not found: {csv_path}")

    rng = np.random.default_rng(seed)
    buckets: dict[str, list[pd.DataFrame]] = {
        s: [] for s in (stratum_of(c, s)
                        for c, subs in SUBCATEGORIES_OF_INTEREST.items()
                        for s in subs)
    }

    usecols = BOTIOT_FEATURES + ["category", "subcategory"]
    reader = pd.read_csv(
        csv_path,
        usecols=usecols,
        chunksize=chunk_size,
        low_memory=False,
        on_bad_lines="skip",
    )
    kept_total = 0
    for chunk_idx, chunk in enumerate(reader):
        if max_chunks is not None and chunk_idx >= max_chunks:
            break
        chunk["category"] = chunk["category"].astype(str).str.strip()
        chunk["subcategory"] = chunk["subcategory"].astype(str).str.strip()
        chunk = chunk[chunk["category"].isin(CLASSES)]
        if chunk.empty:
            continue
        chunk["stratum"] = [
            stratum_of(c, s) for c, s in zip(chunk["category"],
                                             chunk["subcategory"])
        ]
        chunk = chunk[chunk["stratum"].isin(buckets)]

        for stratum, group in chunk.groupby("stratum", sort=False):
            # Deduplicate within stratum/chunk: identical feature vectors add
            # no information to PCA or the CNN and would consume the budget.
            group = group.drop_duplicates(subset=BOTIOT_FEATURES)
            take = min(per_class_per_chunk, len(group))
            idx = rng.choice(len(group), size=take, replace=False)
            buckets[stratum].append(group.iloc[idx])
            kept_total += take

        if (chunk_idx + 1) % 5 == 0:
            print(f"  ... {chunk_idx + 1} chunks read, {kept_total} rows kept")

    # Concatenate, deduplicate across chunks, apply caps.
    parts = []
    for stratum, frames in buckets.items():
        if not frames:
            continue
        df = pd.concat(frames, ignore_index=True)
        df = df.drop_duplicates(subset=BOTIOT_FEATURES)
        category = stratum.split("/", 1)[0]
        cap = None
        if max_per_stratum and stratum in max_per_stratum:
            cap = max_per_stratum[stratum]
        elif max_per_class and category in max_per_class:
            cap = max_per_class[category]
        if cap is not None and len(df) > cap:
            keep = rng.choice(len(df), size=cap, replace=False)
            df = df.iloc[keep]
        print(f"  [{stratum}] {len(df)} unique rows available"
              + (" (capped)" if cap is not None and len(df) >= cap else ""))
        parts.append(df)

    cols = BOTIOT_FEATURES + ["category", "subcategory", "stratum"]
    pool = (pd.concat(parts, ignore_index=True) if parts
            else pd.DataFrame(columns=cols))
    # Shuffle so the pool is not grouped by class or stratum.
    pool = pool.sample(frac=1.0, random_state=seed).reset_index(drop=True)
    return pool


def describe_pool(pool: pd.DataFrame) -> dict[str, int]:
    """Return the per-class counts of the sample pool."""
    return {c: int((pool["category"] == c).sum()) for c in CLASSES}
