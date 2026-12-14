"""
Simulated concept drift: build an ordered multi-concept data stream.

This mirrors the paper's Section IV-B ("we designed five concepts based on
diverse distributions") but scaled down.

What we simulate
----------------
The Bot-IoT CSVs are not time-ordered in a meaningful stream sense. The drift in
this project is therefore **simulated by construction**: we concatenate
consecutive segments ("concepts"), each drawn with a different class-mix from a
disjoint sample pool. This is a synthetic drift schedule, not natural drift in
the original capture, and is labelled as such everywhere.

Two parallel streams
--------------------
To compare "with" and "without" adaptation fairly, we build two streams with the
*same concept structure* from *disjoint records*:

* ``test_stream``  - built from the ``stream_pool`` (35% of the data). Only used
  for evaluation, never for training.
* ``train_stream`` - built from the ``train_pool`` (65%). Its records are
  disjoint from the test stream. When DRPM detects drift at position k of the
  test stream, the retraining step pulls the labelled records of the train
  stream belonging to the concept segment that contains k.

This makes retraining realistic (the new concept's labelled examples come from
a *different* set of flows captured under the same conditions) while making
test-set leakage impossible.

Drift positions are recorded here for evaluation only. The DRPM module never
receives them.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from .data_loader import CLASSES, stratum_of

__all__ = ["ConceptSpec", "DEFAULT_CONCEPTS", "build_stream", "StreamBundle"]


@dataclass(frozen=True)
class ConceptSpec:
    """One concept: a distribution over traffic *strata* for ``size`` samples.

    A stratum is a ``category/subcategory`` pair, e.g. ``DoS/TCP`` or
    ``DoS/UDP``. Weights may therefore be given at class level or at stratum
    level:

    * ``{"DoS": 0.7, "DDoS": 0.2, "Reconnaissance": 0.1}`` is expanded evenly
      across each class's available subcategories;
    * ``{"DoS/TCP": 0.5, "DoS/UDP": 0.2, ...}`` pins the exact variants.

    Mixing the two is allowed; weights are normalised to sum to 1.
    """

    name: str
    weights: dict[str, float]
    size: int


def _expand_weights(weights: dict[str, float],
                    strata_by_class: dict[str, list[str]],
                    stratum_sizes: dict[str, int] | None = None
                    ) -> dict[str, float]:
    """Expand any class-level weights into stratum-level weights.

    A class-level weight is split across that class's subcategories **in
    proportion to how many unique records each has in the pool**, not evenly.
    Even splitting starves small variants (Bot-IoT has only ~1k DoS/HTTP flows
    against ~1M DoS/UDP) and forces the sampler to reuse records, which this
    project reports rather than hides.
    """
    stratum_sizes = stratum_sizes or {}
    expanded: dict[str, float] = {}
    for key, weight in weights.items():
        if "/" in key:            # already a stratum
            expanded[key] = expanded.get(key, 0.0) + weight
            continue
        strata = strata_by_class.get(key, [])
        if not strata:
            raise ValueError(
                f"Concept refers to class '{key}', but the pool has no records "
                f"for it. Available: {sorted(strata_by_class)}")
        sizes = [max(stratum_sizes.get(s, 1), 1) for s in strata]
        total_size = sum(sizes)
        for stratum, size in zip(strata, sizes):
            expanded[stratum] = (expanded.get(stratum, 0.0)
                                 + weight * size / total_size)
    total = sum(expanded.values())
    if total <= 0:
        raise ValueError("Concept weights must sum to a positive value")
    return {k: v / total for k, v in expanded.items() if v > 0}


# Five concepts, scaled down from the paper's Table II.
#
# The paper's concepts change the *frequency of specific attacks*. We model that
# at attack-variant level (category/subcategory), not only at class level,
# because Bot-IoT has strong within-class structure: DoS/TCP flows (stddev 0,
# state 3) and DoS/UDP flows (stddev 1.58, state 4) look nothing alike, and the
# paper itself reports attack types being confused across a drift.
#
#   1. TCP-heavy DoS/DDoS              -> "one protocol dominates" period
#   2. UDP-heavy DoS/DDoS              -> abrupt protocol switch
#   3. Reconnaissance-dominant         -> scanning campaign period
#   4. balanced mix                    -> a calm period
#   5. back to UDP-heavy DoS/DDoS      -> recurring drift (returns to concept 2)
#
# Sizing note: the 35% stream pool holds only ~167 Normal flows, so Normal is
# capped at 3% per concept over 5 x 1000 rows. Normal is therefore much rarer
# than in the paper (12% there); this is a documented consequence of the 5%
# subset, not a design choice.
DEFAULT_CONCEPTS: list[ConceptSpec] = [
    ConceptSpec("C1_TCP_DoS", {
        "Normal": 0.03, "DoS/TCP": 0.55, "DoS/UDP": 0.06, "DoS/HTTP": 0.02,
        "DDoS/TCP": 0.22, "DDoS/UDP": 0.04,
        "Reconnaissance/Service_Scan": 0.06,
        "Reconnaissance/OS_Fingerprint": 0.02,
    }, 1000),
    ConceptSpec("C2_UDP_DoS", {
        "Normal": 0.03, "DoS/TCP": 0.04, "DoS/UDP": 0.58, "DoS/HTTP": 0.02,
        "DDoS/TCP": 0.04, "DDoS/UDP": 0.21,
        "Reconnaissance/Service_Scan": 0.06,
        "Reconnaissance/OS_Fingerprint": 0.02,
    }, 1000),
    ConceptSpec("C3_Recon_scan", {
        "Normal": 0.03, "DoS/TCP": 0.06, "DoS/UDP": 0.04, "DoS/HTTP": 0.02,
        "DDoS/TCP": 0.04, "DDoS/UDP": 0.04,
        "Reconnaissance/Service_Scan": 0.62,
        "Reconnaissance/OS_Fingerprint": 0.15,
    }, 1000),
    ConceptSpec("C4_balanced", {
        "Normal": 0.03, "DoS/TCP": 0.16, "DoS/UDP": 0.16, "DoS/HTTP": 0.03,
        "DDoS/TCP": 0.15, "DDoS/UDP": 0.15,
        "Reconnaissance/Service_Scan": 0.24,
        "Reconnaissance/OS_Fingerprint": 0.08,
    }, 1000),
    ConceptSpec("C5_UDP_DoS_recurring", {
        "Normal": 0.03, "DoS/TCP": 0.04, "DoS/UDP": 0.58, "DoS/HTTP": 0.02,
        "DDoS/TCP": 0.04, "DDoS/UDP": 0.21,
        "Reconnaissance/Service_Scan": 0.06,
        "Reconnaissance/OS_Fingerprint": 0.02,
    }, 1000),
]


@dataclass
class StreamBundle:
    """An ordered stream plus the metadata needed to evaluate drift detection."""

    frame: pd.DataFrame          # columns: features..., category, concept, concept_index
    drift_positions: list[int]   # row indices where a new concept starts
    concept_bounds: list[tuple[int, int]]
    concept_names: list[str]
    realized_mix: dict[str, dict[str, int]]
    reused_records: dict[str, int] = field(default_factory=dict)
    trimmed_windows: int = 0

    @property
    def length(self) -> int:
        return len(self.frame)

    @property
    def labels(self) -> np.ndarray:
        from .preprocessing import CLASS_TO_IDX

        return self.frame["category"].map(CLASS_TO_IDX).to_numpy()

    def reuse_report(self) -> str:
        """Human-readable statement of how much data had to be reused.

        A non-empty report means the sample pool was too small for the requested
        concept schedule; that is a limitation to state, never to hide.
        """
        if not self.reused_records:
            return "No records were reused: every stream row is a distinct flow."
        parts = [f"{cls}: {n} records reused" for cls, n in
                 sorted(self.reused_records.items())]
        return ("Records reused to meet the requested concept sizes -> "
                + "; ".join(parts))


def _draw(pool_by_class: dict[str, np.ndarray], cursor: dict[str, int],
          cls: str, n: int, rng: np.random.Generator,
          pad_counts: dict[str, int]) -> np.ndarray:
    """Take the next ``n`` rows of ``cls`` from its shuffled pool.

    If the pool runs out, cycle back to the start of this class's rows and keep
    taking *unused* rows from there. Only if the class has fewer total rows than
    ``n`` do we fall back to sampling with replacement; every such reuse is
    counted in ``pad_counts`` so the caller can report it instead of hiding it.
    """
    src = pool_by_class[cls]
    if len(src) == 0:
        raise ValueError(f"Class '{cls}' has no records available")

    start = cursor[cls] % len(src)
    if start + n <= len(src):
        out = src[start:start + n]
        cursor[cls] = start + n
        return out

    # Need to wrap around: take the tail, then a slice from the head.
    first = src[start:]
    remaining = n - len(first)
    if remaining <= len(src):
        # Cycle to the head and take distinct rows that were not just used.
        second = src[:remaining]
        pad_counts[cls] = pad_counts.get(cls, 0) + int(remaining)
        cursor[cls] = remaining
        return np.concatenate([first, second])

    # Class is simply too small: sample the shortfall with replacement.
    shortfall = n - len(src)
    extra = rng.choice(len(src), size=shortfall, replace=True)
    pad_counts[cls] = pad_counts.get(cls, 0) + int(shortfall)
    cursor[cls] = 0
    return np.concatenate([src, src[extra]])


def build_stream(
    pool: pd.DataFrame,
    concepts: list[ConceptSpec] | None = None,
    features: list[str] | None = None,
    seed: int = 42,
) -> StreamBundle:
    """Assemble the ordered stream from ``pool``.

    Each concept contributes ``spec.size`` rows, concatenated in order. Within a
    concept the rows are shuffled, so the segment is not sorted by attack
    subcategory. The boundary indices are the simulated drift points.

    Sampling is done at *stratum* level (``category/subcategory``) so that a
    concept can differ from its neighbour in the mix of attack variants even
    when the class mix is the same.
    """
    concepts = concepts or DEFAULT_CONCEPTS
    if "stratum" not in pool.columns:
        raise ValueError(
            "The pool is missing the 'stratum' column. Rebuild it with "
            "scripts/prepare_dataset.py.")
    features = features or [c for c in pool.columns
                            if c not in ("category", "subcategory", "stratum")]
    rng = np.random.default_rng(seed)

    # One shuffled array per stratum; concepts consume slices in order.
    strata_by_class: dict[str, list[str]] = {}
    pool_by_stratum: dict[str, np.ndarray] = {}
    for (category, subcategory), rows in pool.groupby(["category", "subcategory"]):
        stratum = stratum_of(category, subcategory)
        perm = rng.permutation(len(rows))
        pool_by_stratum[stratum] = rows.iloc[perm].to_numpy(dtype=object)
        strata_by_class.setdefault(category, []).append(stratum)
    stratum_sizes = {s: len(arr) for s, arr in pool_by_stratum.items()}

    for cls in CLASSES:
        if cls not in strata_by_class:
            raise ValueError(
                f"No records for class '{cls}' in the pool. Available classes: "
                f"{sorted(strata_by_class)}")

    cursor = {s: 0 for s in pool_by_stratum}
    pad_counts: dict[str, int] = {}
    pieces: list[pd.DataFrame] = []
    bounds: list[tuple[int, int]] = []
    realized: dict[str, dict[str, int]] = {}
    running = 0

    for spec in concepts:
        weights = _expand_weights(spec.weights, strata_by_class, stratum_sizes)
        counts: dict[str, int] = {}
        # Largest-remainder rounding so counts sum exactly to spec.size.
        raw = {s: spec.size * w for s, w in weights.items()}
        floor = {s: int(np.floor(v)) for s, v in raw.items()}
        remainder = spec.size - sum(floor.values())
        frac_order = sorted(raw, key=lambda s: raw[s] - floor[s], reverse=True)
        for i in range(remainder):
            floor[frac_order[i % len(frac_order)]] += 1

        concept_pieces = []
        for stratum, n in floor.items():
            if n <= 0:
                continue
            arr = _draw(pool_by_stratum, cursor, stratum, n, rng, pad_counts)
            counts[stratum] = int(len(arr))
            concept_pieces.append(pd.DataFrame(arr, columns=pool.columns))

        concept_df = pd.concat(concept_pieces, ignore_index=True)
        concept_df = concept_df.sample(frac=1.0, random_state=seed).reset_index(drop=True)
        concept_df["concept"] = spec.name
        concept_df["concept_index"] = len(bounds)
        pieces.append(concept_df)

        start = running
        running += len(concept_df)
        bounds.append((start, running))
        realized[spec.name] = counts

    stream = pd.concat(pieces, ignore_index=True)
    # Make sure the model column order is deterministic. `subcategory` is kept
    # for analysis/diagnostics; `stratum` is an internal bookkeeping column.
    std_cols = ["category", "subcategory", "concept", "concept_index"]
    stream = stream[features + std_cols]

    drift_positions = [b[0] for b in bounds[1:]]
    bundle = StreamBundle(
        frame=stream,
        drift_positions=drift_positions,
        concept_bounds=bounds,
        concept_names=[c.name for c in concepts],
        realized_mix=realized,
        reused_records={k: v for k, v in pad_counts.items() if v > 0},
    )
    if bundle.reused_records:
        print(f"  [warn] {bundle.reuse_report()}")
    return bundle
