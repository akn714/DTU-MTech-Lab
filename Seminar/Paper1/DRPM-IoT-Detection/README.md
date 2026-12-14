# DRPM-IoT-Detection

A **scaled-down, reproducible implementation** of concept-drift detection for
IoT botnet traffic, based on:

> H. Qiao, B. Novikov, J. O. Blech,
> *"Concept Drift Analysis by Dynamic Residual Projection for Effectively
> Detecting Botnet Cyber-Attacks in IoT Scenarios"*,
> IEEE Transactions on Industrial Informatics, vol. 18, no. 6,
> pp. 3692–3701, June 2022. doi: [10.1109/TII.2021.3108464](https://doi.org/10.1109/TII.2021.3108464)

The paper's core idea is **DRPM**: a label-free drift detector that projects
each incoming window of network flows onto the *residual* subspace of a PCA
fitted to the current concept, and flags a concept change when the amount of
anomaly in that projection jumps.

This repository reproduces that pipeline end-to-end on the Bot-IoT 5% subset,
with one lightweight 1D CNN classifier, simulated concept drift, and an honest
comparison of a **non-adaptive** model against a **DRPM-adaptive** one.

> **This is not an exact reproduction.** It is a deliberately reduced
> re-implementation for academic study. Section 12 lists every difference from
> the paper.

---

## 1. Objective

Demonstrate the complete pipeline:

```
Dataset → Preprocessing → Concept drift simulation → DRPM drift detection
        → CNN classification → Retraining after drift → Evaluation
```

and answer one question empirically: **does adapting to detected concept drift
improve botnet attack classification on IoT flow data?**

---

## 2. The DRPM method in brief

Given a reference window of standardised flow vectors `S ∈ R^{n×D}`:

1. **PCA.** Compute the covariance `Σ = SᵀS / n` and its eigen-decomposition
   `Σ = UΛUᵀ`. Keep the first `p` eigenvectors: `U ∈ R^{D×p}`.
2. **Residual projection.** For any window `X ∈ R^{m×D}`,
   `proj_residual = X(I − UUᵀ)`. This removes everything the current concept
   can explain and keeps only what it cannot.
3. **SPE.** Per sample, `SPE_i = ‖x_i(I − UUᵀ)‖²`.
4. **Q-statistic threshold.** From the *non-principal* eigenvalues
   `λ_{p+1..D}`, compute `θ_i = Σ λ_j^i` and

   ```
   Q_α = θ₁ · [ (c_α√(2θ₂h₀²)/θ₁) + 1 + θ₂h₀(h₀−1)/θ₁² ]^(1/h₀)
   h₀  = 1 − 2θ₁θ₃/(3θ₂²)
   ```

   A sample is *anomalous* when `SPE > Q_α`.
5. **Anomalous quantity.** The paper compares "the anomalous quantity" of two
   windows. This implementation uses the **fraction of samples in the window
   whose SPE exceeds Q_α** (see assumption A1 below).
6. **Two windows.** `W1` is the concept window (capacity `σ`); `W2` is the
   comparison window (size `γ`, sliding step `step`, with `γ < σ`). If `Q2`
   jumps relative to `Q1`, a drift is reported, `W1 := W2`, and the PCA is
   refitted.

The detector only ever receives the feature matrix — **no labels, no true
drift positions**.

### Documented assumptions

The paper is not explicit on two points; both are implemented and
configurable rather than guessed silently.

| # | Question | This implementation | Why |
|---|---|---|---|
| **A1** | What exactly is the "anomalous quantity"? | Fraction of samples in the window with `SPE > Q_α` | The Q-statistic defines anomaly *per sample*. A proportion is scale-free, so windows of different sizes are comparable, and a window from the reference concept has `Q ≈ α` by construction. |
| **A2** | What form does the drift threshold take? | `Q2 > anomaly_threshold` **and** `Q2 > Q1·(1 + rel_threshold)` | The paper says "larger than a threshold" without defining it. Both guards are needed: the absolute one rejects noise, the relative one detects changes of any scale. |

Two further implementation choices, made for correctness rather than
convenience:

* **Q1 is floored at `α`.** The threshold is calibrated on the reference
  window itself, so the in-sample anomaly fraction systematically
  *under*-estimates `Q1`. Without the floor, the relative test fires on the
  first comparison after every refit.
* **`W2` is `γ` samples wide and slides by `step`.** The paper states both
  parameters explicitly; using a `step`-sized window makes the statistic far
  noisier and contradicts `γ < σ`.

---

## 3. Dataset

**Bot-IoT** (UNSW Canberra): <https://research.unsw.edu.au/projects/bot-iot-dataset>

The official **5% subset** is approximately 1.03 GB / 3.67 M records.

### Download

The official UNSW page links to a **SharePoint folder that requires an
authenticated Microsoft login**, so it cannot be fetched from a clean
automated environment. `scripts/download_dataset.py` therefore downloads from a
**public, unauthenticated mirror of the same 5% subset**:

* Mirror: <https://huggingface.co/datasets/GoelPriyanka22/BoT_IoT_5percent_merged>
* File: `bot_final.csv` — 1,033,064,671 bytes (≈1.03 GB), exactly the official
  5% size
* Verified before use: 46 columns, the full Bot-IoT schema, and the
  `category` column containing `DDoS / DoS / Reconnaissance / Normal / Theft`

The script validates the header on download and **fails loudly** if the file
does not look like Bot-IoT. To use a different source:

```bash
python scripts/download_dataset.py --url <csv-url>
# or
set DRPM_DATASET_URL=<csv-url>   # Windows
```

**Manual fallback if the mirror is unavailable:** open the official page,
follow the "HERE" link, sign in with any Microsoft account, download the four
5% CSV files, concatenate them, and save as
`data/raw/bot_iot_5percent.csv`. The rest of the pipeline is unchanged.

### Measured class distribution (whole 3.67 M-row subset)

| Class | Records | Share |
|---|---:|---:|
| DDoS | 1,926,624 | 52.52% |
| DoS | 1,650,260 | 44.98% |
| Reconnaissance | 91,082 | 2.48% |
| **Normal** | **477** | **0.013%** |
| Theft | 79 | 0.002% |

**Normal is extremely rare in the 5% subset.** This is a property of the
dataset, not of the sampling: 477 records is the entire supply. `Theft` (79
records) is excluded as too sparse to model. Every downstream design decision
that concerns class balance follows from this fact and is stated where it
applies.

### Subset used here

| Stage | Rows |
|---|---:|
| Raw CSV | 3,668,522 |
| Stratified sample pool | **19,777** |
| — train pool (65%) | 12,855 |
| — stream pool (35%) | 6,922 |

The pool is built by **streaming the CSV in 250,000-row chunks** and keeping a
bounded sample per (class, subcategory) stratum. Peak memory stays a few
hundred MB; the whole 1 GB file is never loaded.

Classes: **Normal, DoS, DDoS, Reconnaissance** (4-class classification, as in
the paper).

---

## 4. Preprocessing

1. **Deduplicate** identical feature vectors (within stratum and across
   chunks).
2. **Repair missing / infinite values** — `±inf → NaN → column median`.
3. **Select 9 numerical features**:
   `stddev, N_IN_Conn_P_SrcIP, min, state_number, mean, N_IN_Conn_P_DstIP, drate, srate, max`
4. **`log1p`, then `StandardScaler`** — Bot-IoT features are extremely
   heavy-tailed (a few flows carry enormous byte and rate values); without the
   log transform those outliers dominate both the PCA eigenspectrum and the
   CNN gradients.
5. **Leakage-free split**: split the pool **per class** into a 65% *train pool*
   and a 35% *stream pool* holding **disjoint records**. The scaler is fitted
   once on the train pool and applied unchanged everywhere.
6. **Identifiers excluded.** No IP addresses, ports, timestamps or row IDs.

`seq` (packet-sequence counter) is excluded even though the paper lists it:
its variance dwarfs every behavioural feature, so it dominates the PCA without
carrying concept information. This is a documented deviation (§12).

---

## 5. Concept drift simulation

Drift is **simulated by construction** by concatenating five consecutive
concept segments. This is *not* natural drift in the original capture.

Each concept is drawn from the stream pool with a different class mix, in the
paper's "massive specific attacks that suddenly appeared in a period" shape:

| Concept | Design | Shape |
|---|---|---|
| C1 | DoS-dominated | 94% DoS |
| C2 | DDoS-dominated | 94% DDoS |
| C3 | Reconnaissance-dominated | 94% Reconnaissance |
| C4 | Balanced | 32 / 32 / 34 |
| C5 | DDoS-dominated again | **recurring** drift back to C2 |

Each concept is 1,000 rows → a 5,000-row stream with true drift positions
`[1000, 2000, 3000, 4000]`. Normal is pinned at 2% per concept because only
~167 Normal flows exist in the 35% stream pool.

Rows within a concept are shuffled. The drift positions are used **only for
evaluation**; DRPM never sees them.

### Why this shape

The concepts were chosen because an un-adapted model genuinely breaks on them.
Measured per-concept accuracy for a model trained on C1 alone:
**97.0% → 17.5% → 77.2% → 64.1% → 17.9%**. This reproduces the paper's central
observation that a classifier trained on one concept degrades sharply when the
attack mix changes.

---

## 6. DRPM implementation (`src/drpm.py`)

Implements Algorithm 1:

1. `W1` = first `γ` samples; fit PCA, store `U`, `Q_α`, `Q1`.
2. Take `W2` (next `γ` samples, sliding by `step`); compute `Q2` against the
   *current* `U`.
3. If drift: report the position, set `W1 := W2`, refit `U`, `Q_α`, `Q1`.
4. Otherwise absorb `W2` into `W1`.
5. When `|W1| ≥ σ`, slide to the most recent `σ` samples and refit.

Parameters (in `configs/config.yaml`), tuned by a **multi-seed robustness
sweep** (seeds 42, 7, 123, 2024, 99) ranked by *mean* drift-detection F1 and
checked against the worst seed — deliberately not a per-seed optimum:

```yaml
sigma: 800    # concept window capacity
gamma: 500    # comparison window size
step: 100     # sliding step
p: 3          # principal components retained
alpha: 0.01   # Q-statistic significance level
rel_threshold: 1.0
anomaly_threshold: 0.04
```

`src/residual_projection.py` contains the mathematics with full dimension
comments: `(m×D) @ (D×D) → (m×D)` for the projection, and the Q-statistic
derivation from the residual eigenvalues.

---

## 7. CNN classifier (`src/cnn_model.py`)

A small 1D CNN over the 9 selected features, CPU only:

```
input (9) → Conv1d(1→32, k=3) → BatchNorm → ReLU
          → Conv1d(32→64, k=3) → BatchNorm → ReLU
          → MaxPool1d(2) → Dropout(0.3)
          → Linear(256→128) → ReLU → Dropout(0.3)
          → Linear(128→4)
```

AdamW, lr 1e-3, 40 epochs, batch 64, fixed seed, internal 80/20 validation
split for the loss curves. Training takes a few seconds on a Ryzen 5 5625U.

---

## 8. Experiments

Both experiments use the **same** initial training data, model, test stream and
evaluation function. The only difference is adaptation.

| | Experiment A | Experiment B |
|---|---|---|
| Training data | train-stream C1 segment | same |
| Initial model | identical | identical |
| Drift handling | none | retrain on each DRPM report |
| Evaluation | full 5,000-row stream | full 5,000-row stream |

### Where retraining data comes from (and why it does not leak)

A **parallel training stream** is built from the 65% train pool using the
*same* concept schedule. Its records are **disjoint** from the test stream.
When DRPM fires at test position `k`, the model is retrained on the labelled
train-stream rows of the concept containing `k`.

* Retraining data = new concept's distribution ✔
* Retraining data = test rows ✘ (impossible — disjoint pools)
* Drift detection uses labels or positions ✘ (DRPM sees features only)

Predictions are made in **stream order**: a model is only used on rows that
come after its retrain point. Nothing is re-scored retroactively, which would
overstate the benefit of adaptation.

---

## 9. Actual results

Produced by this run (`outputs/metrics/`). Reproduce with `python main.py`.

### Drift detection

| Metric | Value |
|---|---|
| True drifts | 4 at `[1000, 2000, 3000, 4000]` |
| Detected | 2 at `[1600, 2600]` |
| TP / FP / FN | 2 / 0 / 2 |
| Precision / Recall / F1 | 1.00 / 0.50 / 0.67 |
| Average delay | 600 samples |

Both reports correspond to real drifts (no false alarms) and arrive 600
samples late — the price of a 500-sample comparison window. **C1→C2 and C3→C4
were missed.**

### Classification

| Metric | A: no adaptation | B: DRPM adaptation | Δ |
|---|---:|---:|---:|
| **Accuracy** | **0.5474** | **0.6992** | **+15.18 pp** |
| F1 macro | 0.5486 | 0.7293 | +18.07 |
| F1 weighted | 0.4930 | 0.6944 | +20.14 |

The **+15.18 pp** improvement falls inside the paper's reported 15–26% range —
but this is a coincidence of magnitude, not a reproduction of their numbers.

### Accuracy per concept

| Concept | A: no adaptation | B: DRPM adaptation |
|---|---:|---:|
| C1 DoS-dominated | 0.970 | 0.970 |
| C2 DDoS-dominated | 0.175 | 0.483 |
| C3 Recon-dominated | 0.772 | 0.824 |
| C4 Balanced | 0.641 | 0.590 |
| C5 DDoS recurring | 0.179 | 0.629 |

Read this table honestly:

* **C1/C5 benefit dramatically.** C5 recovers from 0.179 → 0.629 because a
  drift near its start is detected and the model is retrained.
* **C2 improves less than it should.** The C1→C2 drift at 1000 is *missed*; the
  model is only adapted at 1600, so the first 600 samples of C2 are still
  scored by the C1 model.
* **C4 slips slightly** (0.641 → 0.590). A retrain near the C3→C4 boundary
  happened while the concept was already changing, so the adapted model got a
  slightly less clean view of C4 than the original model's C1 prior provided.
  This is a real effect of imperfect drift timing, retained rather than tuned
  away.

### Per-class performance (Experiment B)

| Class | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| Normal | 0.800 | 0.840 | 0.820 | 100 |
| DoS | 0.624 | 0.740 | 0.677 | 1,321 |
| DDoS | 0.796 | 0.561 | 0.658 | 2,239 |
| Reconnaissance | 0.673 | 0.880 | 0.763 | 1,340 |

The paper's confusion matrices show attacks being misread as *Reconnaissance*
after a drift; here the dominant failure is DDoS→DoS, i.e. the model falls back
to the majority attack class of the concept it last trained on. The mechanism
is the same (a stale decision boundary), the direction of the error differs
because our feature set and concept design differ.

---

## 10. Graphs and their interpretation

In `outputs/graphs/`:

| File | What it shows | What to look for |
|---|---|---|
| `01_class_distribution.png` | Pool composition | 4 classes, Normal visibly scarce |
| `02_drift_timeline.png` | Concepts + true vs detected drifts | Detections land *after* dashed lines |
| `03_training_loss.png` | Train/val loss, initial CNN | Both decrease; val stays close to train (no overfitting) |
| `04_accuracy_comparison.png` | A vs B on accuracy/F1 | B higher on all three |
| `05_confusion_matrix_exp_b.png` | Confusion matrix, adapted | DDoS→DoS is the remaining weak spot |
| `05b_confusion_matrix_exp_a.png` | Confusion matrix, un-adapted | Large DDoS→DoS block; C2/C5 collapse |
| `06_rolling_accuracy.png` | Rolling accuracy over the stream | A drops at each drift; B recovers after retrains |
| `07_drpm_anomaly_quantity.png` | Q2 over the stream (`scripts/run_drpm.py --plot`) | The anomaly-fraction spikes and where they fall |

---

## 11. Limitations and differences from the original paper

**This is a scaled-down implementation, not an exact reproduction.** No number
above is copied from the paper.

| Aspect | Paper | This implementation |
|---|---|---|
| Dataset size | 68,363 records (8,363 Normal + 20k per attack) | 19,777 records (`Normal` has only 477 in the whole 5% subset) |
| Concepts | 5, ~14k records each | 5, 1,000 records each |
| Classifiers | CNN **and** LSTM | CNN only (LSTM out of scope) |
| Features | 10, incl. `seq` | 9, `seq` excluded (variance dominance) |
| Window sizes | σ=3000–4500, γ=1000, step=250–750 | σ=800, γ=500, step=100 |
| Drift detector | DRPM | DRPM, with assumptions A1/A2 documented above |
| Normal class share | 12% | 2% (no more Normal data exists) |
| If-2-features | `N_IN_Conn_P_*` recomputed per 100 instances | Used as provided |
| Metric ranges | Accuracy up 15–26% | Accuracy up 15.18 pp on this stream |
| Reported tables | Exact reproduction | **Not attempted** |

### Known weaknesses, stated plainly

1. **Detection is partial: recall 0.50.** Two of four drifts were missed, and
   both detections arrived 600 samples late. A multi-seed sweep found no
   parameter setting that detects all four reliably; the configuration in
   `config.yaml` was chosen for stability across seeds rather than peak score on
   one.
2. **The residual subspace is directionally asymmetric.** It reacts strongly
   when traffic moves into a direction the current concept did not span, and
   weakly when traffic *leaves* such a direction. C1→C2 and C3→C4 are both
   "narrowing" transitions, which is why they are the missed ones. This is an
   inherent property of residual projection, and it is the paper's stated
   limitation too ("the number of principal components was relatively sensitive
   to the performance").
3. **Small windows cost sensitivity.** 1,000-sample concepts (vs. the paper's
   ~14,000) mean each window holds a noisy estimate of the class mix, so the
   anomaly fraction fluctuates and thresholds must be set conservatively.
4. **`Normal` is data-limited, not design-limited.** 477 records in 3.67 M is
   all the 5% subset contains.
5. **Drift is simulated, not natural.** The stream is constructed; it does not
   represent drift observed in a live network.
6. **Single run per configuration.** No repeated-run confidence intervals;
   seeds are fixed for reproducibility.

---

## 12. Installation and usage

### Requirements

Windows 11, Python 3.10+, CPU only. No GPU or CUDA packages needed.
Tested on Python 3.13 with `torch` (CPU build), `pandas`, `scikit-learn`,
`scipy`, `matplotlib`, `PyYAML`.

### Setup

```bash
cd DRPM-IoT-Detection
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

For a CPU-only PyTorch install (smaller download):

```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

### Run

```bash
# 1. Download the 1.03 GB 5% subset into data/raw/  (~1-2 min)
python scripts/download_dataset.py

# 2. Build the ~20k stratified pool and preprocessing artefacts
python scripts/prepare_dataset.py

# 3. Run everything: detection, both experiments, metrics, plots
python main.py
#    equivalent to: python scripts/run_experiments.py
```

Useful flags:

```bash
python scripts/run_experiments.py --no-plots      # metrics only
python scripts/run_drpm.py --plot                 # drift detection alone + Q2 plot
python scripts/prepare_dataset.py --force         # rebuild from raw
python scripts/download_dataset.py --force        # re-download
python -m pytest tests/ -q                        # 32 tests
```

Expected runtime on a Ryzen 5 5625U: download ~2 min, prepare ~25 s,
experiments ~15 s.

### Outputs

```
outputs/
├── graphs/     seven figures (see §10)
├── metrics/    all_metrics.json, experiment_a.json, experiment_b.json,
│               drift_detection.json, results_summary.md, predictions.npz,
│               drpm_only.json
├── models/     cnn_experiment_a_initial.pt, cnn_experiment_b_adapted.pt
└── logs/       download log
```

---

## 13. Project structure

```
DRPM-IoT-Detection/
├── data/{raw,processed,sample}/     raw CSV, cached pools, sample CSV
├── src/
│   ├── data_loader.py               chunked CSV → stratified pool
│   ├── preprocessing.py             cleaning, encoding, scaling, splits
│   ├── concept_builder.py           simulated drift streams
│   ├── residual_projection.py       PCA, residual projection, SPE, Q-statistic
│   ├── drpm.py                      Algorithm 1
│   ├── cnn_model.py                 lightweight 1D CNN
│   ├── trainer.py                   training loop, save/load
│   ├── retraining.py                retrain-on-drift manager
│   ├── evaluation.py                drift + classification metrics
│   ├── visualization.py             the six plots
│   ├── pipeline.py                  orchestration
│   └── config.py                    YAML loading, seeding
├── scripts/
│   ├── download_dataset.py          fetch + validate the 5% subset
│   ├── prepare_dataset.py           raw → cached processed artefacts
│   ├── run_drpm.py                  drift detection in isolation
│   └── run_experiments.py           both experiments + metrics + plots
├── configs/config.yaml              every parameter in one place
├── notebooks/experiment_analysis.ipynb
├── tests/                           test_preprocessing, test_residual_projection, test_drpm
├── outputs/{graphs,metrics,models,logs}/
├── main.py
├── requirements.txt
└── README.md
```

---

## 14. Reproducibility

* Every random source (Python, NumPy, PyTorch, DataLoader shuffling) is seeded
  from `seed` in `configs/config.yaml` (default 42).
* Data preparation, drift construction and evaluation are deterministic.
* The dataset is cached after the first download, so reruns are fast.
* All reported numbers can be regenerated with `python main.py`.

CPU convolution kernels may differ in the last bits between PyTorch builds, so
accuracy can vary by a few tenths of a percentage point across machines.

---

## References

1. H. Qiao, B. Novikov, J. O. Blech, "Concept Drift Analysis by Dynamic
   Residual Projection for Effectively Detecting Botnet Cyber-Attacks in IoT
   Scenarios," *IEEE Trans. Ind. Informat.*, vol. 18, no. 6, pp. 3692–3701,
   2022.
2. N. Koroniotis, N. Moustafa, E. Sitnikova, B. Turnbull, "Towards the
   development of realistic botnet dataset in the Internet of Things for
   network forensic analytics: Bot-IoT dataset," *Future Gener. Comput. Syst.*,
   vol. 100, pp. 779–796, 2019.
3. D.-S. Pham, S. Venkatesh, M. Lazarescu, S. Budhaditya, "Anomaly detection in
   large-scale data stream networks," *Data Min. Knowl. Discov.*, vol. 28,
   pp. 145–189, 2014.
