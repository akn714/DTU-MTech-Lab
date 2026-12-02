# Model Evaluation in Machine Learning

## 1. Why Model Evaluation?
- Evaluates how well a trained ML model performs.
- Helps determine whether more training data or additional features are required.
- Identifies overfitting and underfitting.
- Checks how well the model predicts unseen data.

## 2. Overfitting, Underfitting & Generalization

- **Overfitting:**
    - Model learns training data too well, including noise.
    - Performs well on training data but poorly on unseen data.
    - Caused by high model complexity / high variance.

- **Underfitting:**
    - Model cannot capture the underlying structure of data.
    - Performs poorly on both training and testing data.
    - Caused by high bias / insufficient model complexity.

- **Generalization:**
    - Ability of a model to perform well on previously unseen data.
    - Main objective of ML model training.

## 3. Bias vs Variance

- **Bias:** Error due to overly simple assumptions made by a model.
    - High bias → Underfitting.
    - Model pays little attention to actual data trends.
    - Example: Using linear regression for exponential data.

- **Variance:** Error due to excessive sensitivity to training data.
    - High variance → Overfitting.
    - Model learns noise along with actual patterns.

**Goal:** Balance bias and variance for good generalization.

## 4. Train / Test / Validation Split

Dataset is divided into subsets:

- **Training Set:** Used to train the model and learn parameters.
- **Validation Set:** Used to evaluate the model during development and tune hyperparameters.
- **Test Set:** Used for final evaluation of model performance.

Typical split:
- Training = 60%
- Validation = 20%
- Testing = 20%

For large datasets (Big Data):
- Training = 98%
- Validation = 1%
- Testing = 1%

**Important Points:**
- Never train on the entire dataset.
- Shuffle data before splitting.
- Validation and test data should come from the same distribution.
- Test set should not be used for hyperparameter tuning.
- Test data should represent future unseen examples.

## 5. Model Selection

- Process of selecting the best model and its hyperparameters.
- Example: Selecting the polynomial degree or regularization parameter (λ).
- Low training error does not guarantee good predictions on unseen data.

**Procedure:**
1. Train different models on the training set.
2. Minimize the cost function J(w) to obtain optimal parameters.
3. Calculate validation error for each model.
4. Select the model with minimum validation error.
5. Evaluate the selected model on the test set.

Polynomial hypothesis (Regression):

$$
h_w(x) = w_0 + w_1x + w_2x^2 + \cdots + w_nx^n
$$

**Error formulas (Regression):**

Training Error:

$$
J_{{train}}(w) = \frac{{1}}{{2m_{{train}}}} \sum_{{i=1}}^{{m_{{train}}}} \left[ h_w(x^{{(i)}}) - y^{{(i)}} \right]^2
$$

Validation Error:

$$
J_{{cv}}(w) = \frac{{1}}{{2m_{{cv}}}} \sum_{{i=1}}^{{m_{{cv}}}} \left[ h_w(x_{{cv}}^{{(i)}}) - y_{{cv}}^{{(i)}} \right]^2
$$

Testing Error:

$$
J_{{test}}(w) = \frac{{1}}{{2m_{{test}}}} \sum_{{i=1}}^{{m_{{test}}}} \left[ h_w(x_{{test}}^{{(i)}}) - y_{{test}}^{{(i)}} \right]^2
$$

- $m$: Total number of samples in the dataset.
- $J_{{cv}}$: Cross-validation error, used for model selection and hyperparameter tuning.
- $J_{{test}}$: Test error, used to estimate the model's final generalization performance on unseen data.
- $X_{{cv}}$: Input features of the cross-validation dataset.
- $y_{{cv}}^{{(i)}}$: Actual target/output value of the $i^{{th}}$ example in the cross-validation dataset.
- $x_{{cv}}^{{(i)}}$: Input features of the $i^{{th}}$ example in the cross-validation dataset.

## 6. Validation Curves

- Plot of model error against a hyperparameter.
- Helps identify the balance between underfitting and overfitting.
- Both training error and validation error are plotted.

**Observations:**
- High Bias: Both training and validation errors are high.
- High Variance: Training error is low, but validation error is high.
- Used to diagnose model complexity and improve performance.

## 7. Learning Curves

- Plot of model learning performance against training experience or number of training examples.
- Helps determine whether more data or additional features can improve performance.

**Types:**
- Training Learning Curve: Measures performance on training data.
- Validation Learning Curve: Measures generalization on validation data.

**High Bias:**
- Training and validation errors are both high.
- Both errors converge to nearly the same value.
- Adding more training data alone will not help.
- Better approach: Add more relevant features.

**High Variance:**
- Training error is low.
- Validation error is high.
- Large gap exists between both errors.
- Adding more training data may improve performance.

## 8. Classification Metrics

Four possible classification outcomes:

- **TP (True Positive):** Predicted positive and actually positive.
- **TN (True Negative):** Predicted negative and actually negative.
- **FP (False Positive):** Predicted positive but actually negative.
- **FN (False Negative):** Predicted negative but actually positive.

### Confusion Matrix

A table representing actual vs predicted classification results.

| | Predicted Positive | Predicted Negative |
|---|---|---|
| Actual Positive | TP | FN |
| Actual Negative | FP | TN |

- Used to evaluate binary and multiclass classification models.

## 9. Accuracy

- Percentage of total predictions that are correct.

Formula:

Accuracy = (TP + TN) / (TP + TN + FP + FN)

**Limitation:**
- Misleading for imbalanced datasets.
- Example: If only 1% of people have a disease, predicting everyone as healthy gives 99% accuracy but detects no patients.

## 10. Precision

- Fraction of predicted positive samples that are actually positive.
- Measures how accurately the model identifies positive cases.
- Useful when False Positives must be minimized.

Formula:

Precision = TP / (TP + FP)

**Example:** Spam detection, sensitive lab access.

## 11. Recall (Sensitivity / True Positive Rate)

- Fraction of actual positive samples correctly identified.
- Measures how many actual positive cases the model detects.
- Useful when False Negatives must be minimized.

Formula:

Recall = TP / (TP + FN)

**Example:** Cancer detection and disease screening.

## 12. Precision vs Recall Tradeoff

- Precision and recall both range between 0 and 1.
- Ideally, both should be 1.
- In practice, improving one may reduce the other.

**High Precision:**
- Low False Positives.
- May have more False Negatives.
- Example: Sensitive lab security.

**High Recall:**
- Low False Negatives.
- May have more False Positives.
- Example: COVID-19 / cancer screening.

## 13. Classification Threshold

- Threshold (T) determines whether a sample is classified as positive or negative.
- h(x) represents the probability of belonging to positive class (y = 1).

Decision rule:

If h(x) > T → Positive class (y = 1)

If h(x) < T → Negative class (y = 0)

**Effect of Threshold:**

- Low threshold (e.g. 0.05):
    - More positive predictions.
    - High Recall, generally low Precision.
    - Fewer False Negatives.

- High threshold (e.g. 0.95):
    - Fewer positive predictions.
    - High Precision, generally low Recall.
    - Fewer False Positives.

**Remember:**
- Increase threshold → Precision generally increases.
- Increase threshold → Recall generally decreases.

## 14. Precision-Recall Curve (PR Curve)
![precisoun_recall_curve](../imgs/precisoun_recall_curve.png)
- Graph between Precision (Y-axis) and Recall (X-axis).
- Each point represents a different classification threshold.
- Helps compare classifiers at different thresholds.
- Focuses on the positive / minority class.

**Important Points:**
- (Recall = 0, Precision = 1): Very high threshold.
- (Recall = 1, Precision = 0): Very low threshold.
- (Recall = 1, Precision = 1): Best possible performance.

**Interpretation:**
- Curve closer to (1,1) indicates better performance.
- A classifier with a curve closer to the top-right generally performs better.

## 15. AUC for PR Curve

- AUC = Area Under the Curve.
- Summarizes the Precision-Recall curve into a single score.
- Used to compare overall performance of different classifiers across thresholds.
- Higher PR-AUC generally indicates better performance.

## 16. F1 Score (F-Score)

- Combines Precision and Recall into a single metric.
- Uses their harmonic mean.
- Useful when both False Positives and False Negatives matter.

Formula:

F1 = 2 × (Precision × Recall) / (Precision + Recall)

- F1 ranges from 0 to 1.
- Higher F1 indicates a better balance between Precision and Recall.

---

## Quick Revision

| Concept | Key Point |
|---|---|
| High Bias | Underfitting |
| High Variance | Overfitting |
| Generalization | Performance on unseen data |
| Training Set | Learn model parameters |
| Validation Set | Tune model / select model |
| Test Set | Final evaluation |
| Validation Curve | Error vs hyperparameter |
| Learning Curve | Performance vs training samples |
| Accuracy | Overall correct predictions |
| Precision | Minimize FP |
| Recall | Minimize FN |
| PR Curve | Precision vs Recall |
| AUC | Overall curve performance |
| F1 Score | Harmonic mean of Precision and Recall |