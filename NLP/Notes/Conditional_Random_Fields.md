notes = rf"""
# Conditional Random Fields (CRF) – Sequence Modeling

## 1. Conditional Random Fields (CRF)

- **CRF:** A probabilistic graphical model used for structured prediction.
- It predicts a complete sequence of labels jointly instead of predicting each label independently.
- Common applications include POS tagging, Named Entity Recognition (NER) and information extraction.

**Example:** For a sentence, CRF predicts the POS tag of every word while considering relationships between neighboring tags.

## 2. Core Idea of CRF

Given:
- Input sequence: \(x = (x_1, x_2, \ldots, x_n)\)
- Label sequence: \(y = (y_1, y_2, \ldots, y_n)\)

CRF directly models the conditional probability:

$$
P(y \mid x)
$$

- It predicts labels based on the given input.
- It does not model how the input sequence is generated.
- It can use multiple, overlapping features of the input.

## 3. Generative vs Discriminative Models

| HMM (Generative) | CRF (Discriminative) |
|---|---|
| Models joint probability \(P(x,y)\). | Models conditional probability \(P(y \mid x)\). |
| Models how input and labels are generated. | Directly predicts labels from input. |
| Uses stronger independence assumptions. | Can use arbitrary, overlapping input features. |
| Uses emission and transition probabilities. | Uses feature functions and learned weights. |

**Key point:** HMM models input and labels together, whereas CRF focuses directly on predicting labels given the input.

## 4. Linear-Chain CRF

- Linear-chain CRF is the most common CRF variant for sequence labeling.
- Each label is connected to its neighboring labels.
- The complete input sequence is available to every label.
- Labels are selected jointly rather than greedily, one token at a time.

**Structure:**

```text
x1      x2      x3      x4
|       |       |       |
y1 ---- y2 ---- y3 ---- y4
```

- \(x\) = Input/observation sequence.
- \(y\) = Predicted label sequence.
- Edges between labels represent dependencies between neighboring labels.

**Important properties:**
- Undirected connections between labels.
- Global conditioning on the input sequence.
- Whole-sequence scoring.

## 5. CRF Probability Formula

The linear-chain CRF probability is:

$$
P(y \mid x) =
\frac{1}{Z(x)}
\exp\left(
\sum_{t=1}^{n}\sum_k
\lambda_k f_k(y_{t-1},y_t,x,t)
\right)
$$

The score of a label sequence is:

$$
S(x,y) =
\sum_{t=1}^{n}\sum_k
\lambda_k f_k(y_{t-1},y_t,x,t)
$$

Therefore:

$$
P(y \mid x) =
\frac{1}{Z(x)}\exp(S(x,y))
$$

**Meaning of symbols:**

| Symbol | Meaning |
|---|---|
| \(f_k\) | Feature function; checks whether a condition is satisfied. |
| \(\lambda_k\) | Learned weight determining feature importance. |
| \(Z(x)\) | Partition function / normalization constant. |
| \(t\) | Position in the sequence. |
| \(n\) | Total number of positions. |
| \(\exp\) | Exponential function. |

### Partition Function

The partition function sums the scores of all possible label sequences:

$$
Z(x) = \sum_{y'} \exp(S(x,y'))
$$

- It ensures that probabilities of all possible label sequences add up to 1.
- It is calculated efficiently using the forward algorithm rather than checking every sequence individually.

## 6. Feature Functions

- Feature functions encode useful information or rules about the input and labels.
- A feature function returns 1 when its condition is satisfied and 0 otherwise.
- Each feature has a learned weight \(\lambda\), determining its contribution to the final score.

### Feature Examples from the Lecture

| Feature | Condition | Weight | Meaning |
|---|---|---:|---|
| \(f_1\) | Current label = N and word is capitalized | 1.2 | Capitalized words may be nouns. |
| \(f_2\) | Current label = V and word ends in '-s' | 1.5 | '-s' may indicate a third-person verb. |
| \(f_3\) | Current label = N and word ends in '-s' | 0.5 | '-s' may also indicate a plural noun. |
| \(f_4\) | Previous label = N and current label = V | 1.5 | Noun → Verb is a possible transition. |
| \(f_5\) | First position and current label = N | 1.0 | Sentences may begin with a noun. |

**Relevance:** Feature functions allow CRF to use word properties, position and relationships between labels during prediction.

## 7. Worked Example – Scoring 'Time flies'

Given:
- Input sequence: \(x = (\text{Time}, \text{flies})\)
- Possible tags: N (Noun), V (Verb).
- Total possible label sequences:

$$
2^2 = 4
$$

Each sequence receives a score by adding its weighted feature values and applying the exponential function.

| Tag Sequence | Weighted Feature Sum | Exponent | Score |
|---|---:|---:|---:|
| NN | 1.0 + 2.0 + 0.3 + 0.5 | 3.8 | 44.7 |
| NV | 1.0 + 2.0 + 1.5 + 2.0 | 6.5 | 665.1 |
| VN | 0.8 + 0.5 + 1.0 + 0.5 | 2.8 | 16.4 |
| VV | 0.8 + 0.5 + 0.2 + 2.0 | 3.5 | 33.1 |

### Step 1: Calculate Partition Function

$$
Z(x) = 44.7 + 665.1 + 16.4 + 33.1
$$

$$
Z(x) \approx 759.4
$$

### Step 2: Calculate Probability

$$
P(y \mid x) = \frac{\text{Score}(y)}{Z(x)}
$$

For NV:

$$
P(NV \mid x) = \frac{665.1}{759.4}
$$

$$
P(NV \mid x) \approx 0.876 = 87.6\%
$$

### Result

- NV has the highest probability (87.6%).
- Predicted tags:
  - Time → Noun (N)
  - flies → Verb (V)

**Relevance:** CRF scores different complete label sequences and selects the most probable one.

## 8. Training and Inference

- **Training:** CRF learns feature weights from labeled training data.
- **Inference:** CRF predicts the best label sequence for a new input.

The lecture mentions:
- Forward-backward algorithm.
- Gradient ascent.
- Viterbi algorithm.

### A. Forward Algorithm

- Calculates the partition function \(Z(x)\).
- Efficiently sums the scores of all possible label sequences.
- Avoids brute-force enumeration of every sequence.

**Basic working:**

```text
1. Initialize scores for possible labels at the first position.
2. Move through the sequence position by position.
3. Combine scores from possible previous labels.
4. Sum the resulting scores to obtain Z(x).
```

### B. Gradient Ascent

- Used during training to learn feature weights.
- Updates weights to improve the model's likelihood on training data.

### C. Viterbi Algorithm

- Finds the single best label sequence.
- Uses dynamic programming instead of checking every possible sequence.
- Keeps the highest-scoring path reaching each label at every position.
- Uses backpointers to reconstruct the complete best sequence.

**Objective:**

$$
y^* = \arg\max_y P(y \mid x)
$$

**Basic pseudocode:**

```text
Initialize scores for all possible starting labels

For each position in the sequence:
    For each current label:
        Find the best previous label
        Store the highest score
        Save the previous label as a backpointer

Trace back through the stored pointers
Return the best label sequence
```

### Time Complexity

$$
O(n \times |Tags|^2)
$$

Where:
- \(n\) = Number of input tokens.
- \(|Tags|\) = Number of possible labels.

## 9. Applications of CRF

| Application | Use |
|---|---|
| Named Entity Recognition (NER) | Identifies people, organizations and locations. |
| POS Tagging | Assigns grammatical categories to words. |
| Text Chunking | Groups words into phrases such as noun phrases and verb phrases. |
| Bioinformatics | Gene prediction and protein secondary-structure labeling. |
| Information Extraction | Extracts dates, addresses and prices from text. |
| Image Segmentation | Labels pixels or regions using spatial CRFs. |

## 10. Modern Use – BiLSTM-CRF

- BiLSTM-CRF is a hybrid approach combining BiLSTM and CRF.
- It combines neural sequence modeling with CRF-based structured label prediction.
- Mentioned in the lecture as a modern CRF approach.

---

## Important Topics for Revision

- Definition and purpose of Conditional Random Fields.
- Core idea: \(P(y \mid x)\).
- Generative vs Discriminative models (HMM vs CRF).
- Linear-Chain CRF structure and properties.
- CRF Probability Formula and its components.
- Score Function and Partition Function \(Z(x)\).
- Feature Functions and learned weights.
- Feature function examples.
- Worked numerical example: 'Time flies'.
- Training and Inference in CRF.
- Forward Algorithm and its use in calculating \(Z(x)\).
- Gradient Ascent.
- Viterbi Algorithm, backpointers and time complexity.
- Applications of CRF.
- BiLSTM-CRF.