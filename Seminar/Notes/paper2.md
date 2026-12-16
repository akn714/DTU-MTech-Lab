## Proposed methodology: Three-stage architecture

### Stage 1: Unsupervised Anomaly Detection
***Purpose:*** Identify unusual network traffic that might represent an unknown attack.
It uses two algorithms:
1. Deep Autoencoder: Learns the normal patterns of network traffic. If incoming traffic differs significantly from what it learned, its reconstruction error increases.
2. Isolation Forest: Identifies unusual data points that are different from normal traffic.

Their scores are combined to generate an anomaly score.
- If the score is below a threshold → provisional benign traffic.
- If the score crosses the threshold → send the traffic for further analysis in Stage 3.
Important: Both algorithms are trained using only benign (normal) traffic.

### Stage 2: Supervised Classification
***Purpose:*** Learn to classify known types of attacks.

The authors use a Feedforward Deep Neural Network (DNN).
- Trained using labeled CICIDS2017 data.
- Learns 15 traffic categories.
- Extracts useful feature representations.
- Transfers its learned weights to Stage 3.

**Important:** Stage 1 and Stage 2 operate in parallel. Stage 1 does not provide its anomaly scores as input to Stage 2.

### Stage 3: Hybrid Low-Shot Adapter (H-LSA)
***Purpose:*** Adapt the previously trained model to a new network environment using a small labeled dataset.

Suppose the model was trained on CICIDS2017 but is now deployed on BCCC-2024. (These 2 are different datasets)

Instead of training everything from scratch:
1. Transfer the trained DNN weights from Stage 2.
2. Freeze the Batch Normalization layers to preserve learned statistical information.
3. Fine-tune the remaining network weights using a small target dataset.
4. Generate feature embeddings for the samples.
5. Use a prototype-based cosine-kNN classifier to classify unseen traffic.

> **Prototype:** A prototype is simply the average feature representation of a particular class.
>
> For example:
> - Benign prototype = average representation of benign traffic.
> - Malicious prototype = average representation of malicious traffic.

When new traffic arrives, the system compares its representation with these prototypes and nearby training examples using cosine similarity.

The closest matches help determine whether the traffic is benign or malicious.

### Comparisions
![comparisions](imgs/paper2_model_comparisions.png)