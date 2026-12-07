## 1. Bayes Classifier

- Uses Bayes' Theorem to calculate the probability that a given data point belongs to a particular class.
- Considers the joint probability of all features.
- Does not require the assumption that features are independent.
- Predicts the class with the highest posterior probability.

## 2. Gaussian Classifier

- Assumes that the data features follow a Gaussian (Normal) distribution, which has a bell-shaped curve.
- Calculates probabilities using the mean and variance of the data.
- Commonly used when features contain continuous numerical values.
- Can account for relationships between features, depending on the covariance model.

## 3. Naive Bayes Classifier

- Uses Bayes' Theorem but assumes that all features are conditionally independent given the class.
- Calculates the probability of each feature separately and multiplies them together.
- Simple, fast, and computationally efficient.
- Commonly used in spam detection and text classification.

# 2. Differences Between the Three

| Basis | Bayes Classifier | Gaussian Classifier | Naive Bayes Classifier |
|---|---|---|---|
| **Basic concept** | Uses Bayes' Theorem | Uses Gaussian distribution with Bayesian classification | Uses Bayes' Theorem with independence assumption |
| **Main assumption** | No specific independence assumption | Features follow a normal distribution | Features are conditionally independent given the class |
| **Distribution** | General probability distribution | Normal (bell-shaped) distribution | Depends on the variant |
| **Features** | Discrete or continuous | Mainly continuous numerical data | Discrete or continuous |
| **Calculation** | Uses joint probability | Uses mean, variance, and possibly covariance | Calculates individual feature probabilities |
| **Complexity** | Can be computationally expensive | Depends on covariance model | Generally computationally efficient |
| **Example** | General probabilistic classification | Classifying flowers using petal measurements | Email spam detection |
