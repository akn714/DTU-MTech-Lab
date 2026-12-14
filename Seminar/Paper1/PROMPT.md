# Project: Scaled-Down Implementation of DRPM for IoT Botnet Attack Detection

I need to implement a simplified, working version of the research paper:

**"Concept Drift Analysis by Dynamic Residual Projection for Effectively Detecting Botnet Cyber-Attacks in IoT Scenarios" (IEEE Transactions on Industrial Informatics, 2022).**

This is an academic seminar implementation that I must submit tomorrow. Prioritize a working, understandable, reproducible implementation over exact replication of the paper.

## 1. Important scope and simplifications

Do NOT implement the entire paper.

Use these simplifications:

- Use the official Bot-IoT **5% dataset subset**, not the full dataset.
- Download the dataset yourself using Python or another reliable method.
- After downloading, select a small subset of approximately 5,000–10,000 records initially. Increase to at most 20,000 only if the implementation runs comfortably.
- Use only one classifier: **a lightweight 1D CNN**. Do not implement LSTM.
- Implement the central idea of Dynamic Residual Projection Method (DRPM), not every experimental detail from the paper.
- Use a small number of features and four classes where available: Normal, DoS, DDoS, and Reconnaissance.
- Use smaller window sizes and fewer experiments.
- Do not reproduce all paper tables or claim exact reproduction of its results.

The final project should demonstrate this pipeline:

Dataset → Preprocessing → Concept Drift Simulation → DRPM Drift Detection → CNN Classification → Retraining after Drift → Evaluation.

## 2. Hardware constraints

My system:
- Windows 11
- AMD Ryzen 5 5625U processor
- 16 GB RAM
- Integrated AMD Radeon graphics
- No dedicated NVIDIA GPU

Requirements:
- The project must run on CPU.
- Avoid unnecessarily large models.
- Avoid loading the entire dataset into RAM.
- Use Pandas chunking or other memory-efficient methods where appropriate.
- Keep training time low.
- Use Google Colab only as an optional alternative, not a requirement.

## 3. Dataset download — do this yourself

Official dataset source:

https://research.unsw.edu.au/projects/bot-iot-dataset

The official page describes a 5% subset consisting of four CSV files, approximately 1.07 GB in total.

Your responsibilities:

1. Inspect the official UNSW page and identify the actual download link and instructions.
2. Attempt to download the official 5% Bot-IoT subset automatically.
3. Create `scripts/download_dataset.py` to handle the download.
4. Save downloaded files inside `data/raw/`.
5. If the official download requires browser authentication, a manual confirmation, or another step that cannot be automated, explain exactly what I need to do and where to place the files. Do not pretend the download succeeded.
6. Do not download the full dataset.
7. Do not silently substitute an unofficial dataset or a different benchmark.
8. If an alternative mirror is necessary, explain its origin and verify that it contains the Bot-IoT data before using it.

After downloading:
- Inspect CSV filenames, columns, labels, and class distributions.
- Read the files efficiently.
- Select a small subset.
- Save the reduced dataset in `data/processed/`.
- Do not repeatedly download or preprocess the same data.
- Keep a small sample CSV in `data/sample/` for testing.

**Important:** The Normal class may be much smaller than the attack classes. Inspect the actual class distribution before sampling. Never fabricate records or silently oversample. If a class has insufficient examples, report this and adapt the experiment transparently.

## 4. Preprocessing

Implement:
- Remove duplicate records where appropriate.
- Handle missing and infinite values.
- Select a small set of useful numerical features.
- Exclude identifiers and target-label leakage.
- Encode the target classes.
- Apply StandardScaler.
- Use a reproducible random seed.
- Split data into training and testing sets without leakage.

Use the available Bot-IoT labels to map records into the four selected classes.

If a required class is unavailable or cannot be reliably mapped, explain the issue and use only the classes supported by the downloaded data. Document the final class mapping.

Save the processed dataset and preprocessing configuration.

## 5. Simulate concept drift

The paper studies changes in network traffic distributions over time.

Create a simple stream with multiple consecutive concepts:

- Concept 1: one distribution of traffic classes.
- Concept 2: a changed distribution.
- Concept 3: another changed distribution.

Construct these concepts by changing the class composition and/or selecting different portions of the available records.

Keep the sequence ordered. Record the exact positions where the simulated changes occur.

The drift positions must be known only for evaluation. **DRPM must not use these labels or known drift positions to detect drift.**

Clearly distinguish simulated concept drift from naturally occurring drift in the original dataset.

## 6. Implement the core DRPM method

Implement the main idea from the paper: Dynamic Residual Projection Method.

Understand and implement the following concepts:

- Principal Component Analysis (PCA).
- Principal subspace.
- Residual subspace.
- Residual projection.
- Squared Prediction Error (SPE).
- Q-statistic threshold.
- Dynamic window and reference window.
- Drift detection based on changes in residual projection statistics.

The residual projection is based on:

`S(I - UU^T)`

where:
- `S` represents the data matrix.
- `U` contains the selected principal components.
- `I - UU^T` represents the residual subspace projection matrix.

Use a mathematically correct implementation. Explain the dimensions of the matrices in comments.

Implement a simplified DRPM algorithm with:
- A small reference window.
- A smaller sliding/current window.
- PCA-based residual projection.
- SPE/Q-statistic calculations.
- A drift detection condition based on the paper's approach.
- Updating the reference window after detected drift.

Use configurable parameters. Start with small values suitable for the reduced dataset.

Do not replace DRPM with a generic statistical drift detector such as ADWIN or Page-Hinkley. The central residual projection idea must remain.

If an exact detail cannot be established from the paper, document the assumption rather than inventing a formula.

## 7. CNN classifier

Implement only a lightweight 1D CNN.

Requirements:
- Input: selected numerical network traffic features.
- Output: selected traffic classes.
- Keep the architecture small.
- Use PyTorch.
- Support CPU training.
- Use a fixed random seed.
- Include training and validation loss.
- Save the trained model.

Avoid complex architectures and excessive tuning.

## 8. Compare two approaches

Run two experiments:

**Experiment A — Without drift adaptation**
- Train the CNN on the initial training data.
- Evaluate it on the complete ordered test stream.
- Do not update the model after concept drift.

**Experiment B — With DRPM-based adaptation**
- Process the stream using DRPM.
- When DRPM detects drift, trigger model retraining.
- Retrain using the available recent training window or accumulated labeled training data.
- Continue evaluating the stream.

Use the same data split and evaluation methodology for both approaches.

Make sure the comparison is fair and explain how the retraining data is obtained. Do not use future test labels to train the model.

## 9. Evaluation

Calculate:
- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion matrix.
- Drift detection precision, recall, and F1-score where meaningful.
- Detection delay relative to the known simulated drift positions.

Generate only useful plots:
1. Class distribution.
2. Concept drift timeline showing actual and detected drift positions.
3. CNN training/validation loss.
4. Accuracy comparison between the two experiments.
5. Confusion matrix.

Do not invent results. Generate all tables and plots from actual program execution.

## 10. Folder structure

Create this structure:

DRPM-IoT-Detection/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── sample/
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── concept_builder.py
│   ├── residual_projection.py
│   ├── drpm.py
│   ├── cnn_model.py
│   ├── trainer.py
│   ├── retraining.py
│   ├── evaluation.py
│   └── visualization.py
│
├── scripts/
│   ├── download_dataset.py
│   ├── prepare_dataset.py
│   ├── run_drpm.py
│   └── run_experiments.py
│
├── configs/
│   └── config.yaml
│
├── notebooks/
│   └── experiment_analysis.ipynb
│
├── tests/
│   ├── test_preprocessing.py
│   ├── test_residual_projection.py
│   └── test_drpm.py
│
├── outputs/
│   ├── graphs/
│   ├── metrics/
│   ├── models/
│   └── logs/
│
├── requirements.txt
├── README.md
├── .gitignore
└── main.py

Do not create unnecessary files or complicated abstractions.

## 11. Execution commands

The project should support simple commands such as:

`python scripts/download_dataset.py`

`python scripts/prepare_dataset.py`

`python main.py`

`python scripts/run_experiments.py`

Make sure these commands work from the project root on Windows.

## 12. README and final submission

Write a proper README containing:

1. Project title and objective.
2. Research paper reference.
3. Short explanation of the DRPM method.
4. Dataset source and download instructions.
5. Dataset subset size and selected classes.
6. Preprocessing steps.
7. Concept drift simulation method.
8. DRPM implementation explanation.
9. CNN architecture.
10. Experiment setup.
11. Actual evaluation results.
12. Graphs and their interpretation.
13. Limitations and differences from the original paper.
14. Installation and execution instructions.

Explicitly state that this is a scaled-down implementation and not an exact reproduction.

## 13. Implementation workflow — deadline is tomorrow

Work in this order and prioritize getting a working result.

**Phase 1 — Setup and dataset**
- Create the folder structure.
- Create the virtual environment instructions and requirements.
- Implement and run the dataset downloader.
- Inspect the downloaded dataset and class distribution.
- Create the reduced dataset.

**Phase 2 — Core implementation**
- Implement preprocessing.
- Implement concept construction and simulated drift.
- Implement residual projection and DRPM.
- Test drift detection using a small synthetic input before running the real dataset.

**Phase 3 — Classification**
- Implement the lightweight CNN.
- Train and evaluate it.
- Implement the two comparison experiments.

**Phase 4 — Submission**
- Generate graphs and metrics.
- Run the complete pipeline.
- Fix errors.
- Complete README.
- Verify that the project runs from a clean environment.

Do not spend time on optional improvements until the complete pipeline works.

## 14. Important instructions

- First inspect the research paper PDF available in the project files. Focus on residual subspace projection, SPE/Q-statistic, DRPM Algorithm 1, and the Bot-IoT experimental setup.
- Do not copy the paper's reported metrics and present them as our results.
- Do not fabricate dataset records, drift detections, or evaluation metrics.
- Do not claim exact reproduction.
- Keep code readable and add comments explaining important mathematical steps.
- Handle Windows paths correctly.
- Use CPU-compatible dependencies.
- Avoid unnecessary GPU libraries.
- Add basic tests for the mathematical and data-processing components.
- If something fails, diagnose and fix it instead of skipping it.
- If the official dataset cannot be downloaded automatically, clearly tell me the exact manual step required.

**Start immediately with Phase 1. Do not attempt all phases at once.** First create the structure, inspect the paper and dataset source, and get the dataset download working. Then continue through the remaining phases as quickly as possible. Since the deadline is tomorrow, prioritize a complete, executable implementation over extra features.