# NLP Day 2 – N-Grams, POS Tagging & Lexical Resources

## 1. N-Grams

- **N-Gram:** A contiguous sequence of 'n' items (words) from a text.
- Used to understand word sequences and estimate the probability of the next word.

### Types of N-Grams

Example sentence: "Data drives smart decisions"

| Type | Meaning | Example |
|---|---|---|
| Unigram (n=1) | Single words | Data, drives, smart, decisions |
| Bigram (n=2) | Overlapping pairs | Data drives, drives smart, smart decisions |
| Trigram (n=3) | Overlapping triplets | Data drives smart, drives smart decisions |

## 2. Estimating N-Gram Probability

**Maximum Likelihood Estimation (MLE):** Estimates probability by counting how often a word sequence occurs in a training corpus.

### Bigram probability formula

P(word_n | word_n-1) = Count(word_n-1, word_n) / Count(word_n-1)

**Example:**
- "data drives" appears 6 times.
- "data" appears 10 times as the first word of a bigram.

P(drives | data) = 6 / 10 = **0.6**

## 3. Applications of N-Grams

1. **Text Representation:** Represents documents using frequency vectors of n-grams. Bigrams such as "free money" and "act now" can help identify spam.
2. **Language Modeling:** Predicts the next word using the previous n-1 words. Used in autocomplete, predictive text and speech recognition.
3. **Spelling Correction:** Character-level n-grams help identify misspellings because incorrect words often share character sequences with the correct word.

## 4. Spelling Correction with N-Grams

The process combines candidate generation with language-model scoring.

**Steps:**
1. Find dictionary words within a small edit distance of the misspelled word.
2. Replace the incorrect word with each candidate and calculate the sentence probability using a bigram/trigram model.
3. Select the candidate that gives the highest overall probability.

**Example:**
- Input: "I want peace of cake"
- Candidates: peace, piece
- "piece of cake" has a higher probability than "peace of cake".
- Corrected sentence: "I want piece of cake".

## 5. Edit Distance (Levenshtein Distance)

- Minimum number of edits required to convert one string into another.
- It allows three operations:

| Operation | Meaning |
|---|---|
| Insertion | Add a character |
| Deletion | Remove a character |
| Substitution | Replace one character with another |

**Examples:**
- "helo" → "hello": Distance = 1 (one insertion).
- "recieve" → "receive": Distance = 2 (two substitutions).

**Relevance:** Used in spelling correction to generate possible correct words.

## 6. Challenges of N-Gram Models

### A. Data Sparsity
- As n increases, the number of possible n-grams grows rapidly.
- Many valid sequences may never appear in the training corpus.
- Unseen sequences can receive zero probability.

### B. Corpus Dependency
- Model performance depends heavily on its training corpus.
- A model trained on news articles may perform poorly on casual conversations.
- New-domain word sequences may be unseen, causing poor predictions.

## 7. Smoothing Techniques

**Smoothing:** Redistributes probability mass so that unseen sequences do not receive zero probability.

| Technique | Explanation |
|---|---|
| Laplace (Additive) Smoothing | Adds 1 to every count before calculating probabilities. |
| Add-k Smoothing | Adds a small constant k (e.g., 0.1) instead of 1. |
| Back-off (Katz) | If a higher-order n-gram has zero count, uses a lower-order n-gram (trigram → bigram → unigram). |
| Interpolation | Combines probabilities from multiple n-gram orders using weights. |

## 8. Part-of-Speech (POS) Tagging

- POS tagging assigns a grammatical category to each word based on its meaning, position and context.
- Common categories include nouns, verbs, adjectives, adverbs and determiners.

**Example:** "The quick brown fox jumps over the lazy dog"

| Word | POS Tag | Meaning |
|---|---|---|
| The / the | DT | Determiner |
| quick, brown, lazy | JJ | Adjective |
| fox, dog | NN | Singular noun |
| jumps | VBZ | Verb, 3rd person singular |
| over | IN | Preposition |

## 9. Methods of POS Tagging

### A. Rule-Based
- Uses manually written grammatical rules to assign tags.
- Example: A word ending in "-ing" and following "is" may be tagged as VBG.

**Rules from the lecture:**
- R1: Word ending in "-ing", not preceded by "is"/"was" → likely VBG.
- R2: Word following a determiner (DT), if it is not an adjective → likely NN.
- R3: Word ending in "-ly" → likely RB (adverb).
- R4: Word ending in "-ed", following a pronoun → likely VBD (past-tense verb).

**Strength:** Transparent and interpretable.

**Weakness:** Brittle; exceptions can break rules, and adapting to new domains requires rewriting rules.

### B. Statistical
- Learns probabilities from large, manually tagged text corpora.
- Uses statistical models to determine the most likely tag based on words and surrounding tags.
- Examples: HMM, Maximum Entropy and Conditional Random Fields (CRF).

### C. Neural
- Combines word embeddings with deep-learning architectures.
- Examples:
  - BiLSTM taggers
  - Transformer-based taggers (e.g., BERT)

## 10. Hidden Markov Model (HMM) for POS Tagging

- HMM is a statistical model that treats POS tags as hidden states that generate the observed words.
- It learns probabilities from an annotated corpus.

**Main components:**

1. **States:** Possible POS tags such as NN, VB, DT and JJ.
2. **Transition Probability:** Probability of one tag following another. Example: DT → NN is common.
3. **Emission Probability:** Probability of a particular word being generated by a given tag.
4. **Initial Probability:** Probability of a tag occurring at the beginning of a sentence.

**Relevance:** HMM helps find the most likely sequence of POS tags for a sentence.

## 11. Viterbi Algorithm

- A dynamic programming algorithm used to find the single most likely sequence of hidden states (POS tags).
- Checking every possible tag sequence is exponentially expensive.
- Viterbi keeps only the best partial path to each state at every step, avoiding the need to enumerate all sequences.

**Example from the lecture:**

Sentence: "Time flies fast"

Selected tag sequence:

Time / NN → flies / VBZ → fast / RB

**Basic working:**
1. Consider possible tags for each word.
2. Calculate probabilities for possible transitions and word emissions.
3. Keep the highest-probability partial path at each step.
4. Trace back the selected path to obtain the best tag sequence.

### Viterbi for Spelling Correction

The same decoding idea can select the best sentence-wide spelling correction.

**Steps:**
1. Take a sentence containing a suspected spelling error.
2. Generate candidate words using edit distance; candidates act as possible states.
3. Calculate transition probabilities (language model) and observation probabilities (typo likelihood).
4. Calculate the Viterbi score at each step, keeping the best path.
5. Trace back the selected path to obtain the corrected sentence.

## 12. WordNet

- WordNet is a large lexical database that organizes English words according to meaning.
- It groups synonyms into sets called **synsets**.
- Each synset represents one distinct concept.
- Synsets are connected through meaning-based relationships.

**Example Synset:** {car, automobile}

Both words refer to the same underlying concept.

### Core Relations in WordNet

| Relation | Meaning | Example |
|---|---|---|
| Hypernymy | Is-a / broader concept | Beverage → drink |
| Hyponymy | Kind-of / narrower concept | Tulip → flower |
| Meronymy | Part-of | Engine → automobile |
| Antonymy | Opposite meaning | Fast ↔ slow |

## 13. WordNet as a Graph

- WordNet can be represented as a graph.
- **Nodes:** Concepts or word senses (synsets).
- **Edges:** Semantic relationships between concepts.

**Important properties:**
- Hypernym/hyponym relationships form a directed hierarchy from broader to narrower concepts.
- Synonymy and antonymy relationships are symmetric (undirected).
- Multiple relationship types can connect the same pair of concepts.

**Diagram (Page 17):**

```
vehicle
├── car
├── bicycle
└── truck
```

- Car → wheel (part-of / meronymy)
- Truck ↔ automobile (synonymy, as illustrated in the slide)

## 14. Applications of WordNet

1. **Word Sense Disambiguation (WSD):** Identifies the correct meaning of an ambiguous word based on context.
2. **Semantic Similarity:** Measures how closely two words or concepts are related in meaning.
3. **Ontology Building:** Creates structured knowledge hierarchies using concept relationships.
4. **Knowledge Graph Integration:** Connects lexical meaning to larger structured knowledge bases.

## 15. Graph Centrality for Word Sense Disambiguation

**Centrality:** Measures how well-connected or important a node is within a graph.

It can help identify the correct meaning of an ambiguous word.

**Steps:**
1. Treat WordNet as a graph, where nodes represent word senses (synsets) and edges represent semantic relationships.
2. For an ambiguous word, build a subgraph containing candidate senses of the words in its context.
3. Calculate a centrality score for each candidate sense based on its connections to other word senses.
4. Select the candidate with the highest centrality as the most contextually appropriate meaning.

**Relevance:** Helps perform unsupervised Word Sense Disambiguation using graph connectivity.

## 16. Applications of Centrality in NLP

| Application | Use |
|---|---|
| Keyword Extraction | Words with high centrality in a co-occurrence graph represent important concepts. |
| Text Summarization | Selects central sentences from a sentence-similarity graph as summary candidates. |
| Information Retrieval | Term centrality in a semantic network can help improve result ranking. |
| Word Sense Disambiguation | Selects the most central candidate sense as the likely intended meaning. |

---

## Important Topics for Revision

- N-Grams: Unigram, Bigram and Trigram.
- Maximum Likelihood Estimation (MLE) and Bigram Probability Formula.
- Applications of N-Grams.
- Spelling Correction using N-Grams.
- Edit Distance (Levenshtein Distance) and its operations.
- Data Sparsity and Corpus Dependency.
- Smoothing: Laplace, Add-k, Back-off and Interpolation.
- POS Tagging and common POS tags.
- Rule-Based, Statistical and Neural POS Tagging.
- HMM: States, Transition, Emission and Initial Probabilities.
- Viterbi Algorithm and its working.
- Viterbi for Spelling Correction.
- WordNet, Synsets and Semantic Relations.
- WordNet as a Graph.
- Applications of WordNet.
- Graph Centrality and Word Sense Disambiguation.
- Applications of Centrality in NLP.