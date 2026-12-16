## Paper 1

In **concept drift**, *concept* means the underlying relationship between input data (features) and output (target) that an ML model learns.

Its proposed solution is called **Dynamic Residual Projection Method (DRPM)**. The authors combine concept drift detection with CNN and LSTM classifiers to improve botnet attack detection in IoT networks.

![drpm-paper1](imgs/drpm_paper1.png)

#### Data Drift vs Concept Drift
Data Drift:
- A change in the distribution of input data (features) over time.

Concept Drift:
- A change in the relationship between input features and the target variable over time.
- Eg. Same input email which was classified ham before can become spam email now.

#### 4 Types of Drift Discussed
The authors discuss four types of concept drift:
1. Abrupt drift: Sudden change in data patterns.
2. Gradual drift: Old and new patterns coexist for some time.
3. Incremental drift: Data patterns change progressively.
4. Recurring drift: An earlier pattern appears again.

### What is the proposed solution?
The authors propose: ***Dynamic Residual Projection Method (DRPM)***

Its purpose is to detect concept drift in continuous data streams without depending on data labels.

The main idea:
1. Learn the existing network traffic pattern.
2. Monitor incoming traffic.
3. Identify unusual data points.
4. Measure whether unusual behaviour has increased.
5. Detect a concept drift when the increase crosses a threshold.
6. Retrain the attack classifier for the new concept.

> The paper combines this method with two classification models:
> - CNN (Convolutional Neural Network)
> - LSTM (Long Short-Term Memory)

### Understanding Residual Projection
Suppose network traffic contains 10 features. PCA can identify the principal components that explain most of the variation.
#### PCA
- [reference lecture](imgs/https://www.youtube.com/watch?v=Dv-Kk7PDEas&t=182s)

![PCA](imgs/PCA.png)

#### Residual Projection
Residual projection examines the remaining information that is not represented by those selected principal components.

In simple terms:
- Principal subspace = patterns the model has learned.
- Residual subspace = information not explained by those patterns.
- Large residual = potentially unusual observation.

#### Formula of Residual Projection
$
[
P_{\text{residual}}=S(I-UU^T)
]
$


### How does DRPM work?
Core contribution of the paper
The method uses two sliding windows.
Window	Purpose
- $W_1$: Dynamic concept window; stores the current learned concept
- $W_2$: Fixed window; examines incoming samples

The dynamic window has capacity $\sigma$, and the fixed window has size $\gamma$, where:
- $[\gamma < \sigma]$

### Bot-IOT Dataset
The original dataset contains more than 70 million traffic records.

For their experiments, the authors construct a smaller dataset:

![bot-iot-dataset](imgs/bot_iot_dataset.png)

### CNN
- 3 layers
```py
self.features = nn.Sequential(
    nn.Conv1d(1, c1, kernel_size, padding=pad),
    nn.BatchNorm1d(c1),
    nn.ReLU(),
    nn.Conv1d(c1, c2, kernel_size, padding=pad),
    nn.BatchNorm1d(c2),
    nn.ReLU(),
    nn.MaxPool1d(2),
    nn.Dropout(dropout),
)

```

### Basics
- **Variance:** Measures how spread out numbers are from their average.
- **Standard Deviation:** Measures how far numbers typically are from their average.
- **Covariance:** Measures whether two variables move together or in opposite directions.

### What exactly is \(D(k)\)?

$D(k)$ is a collection of anomalous quantities, not residual projections themselves.
- First, calculate residual projection:
  $[ P=W(I-UU^T) ]$
- Then calculate the norm of each sample's residual:
  $[ C(j,k)=|P(j,:)| ]$
- Store these anomalous quantities in $D(k)$.

### Values choosen in the paper
| Parameter | Value |
|---|---:|
| Significance level $\alpha$ | 0.001 |
| Confidence level | 0.999 (99.9%) |
| Dynamic window $\sigma$ | 3000 |
| Fixed window $\gamma$ | 1000 |
| Sliding step | 250 |
| Principal components $p$ | 6 |
| Training data | 65% |
| Validation data | 35% |