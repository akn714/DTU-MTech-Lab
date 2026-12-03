# Introduction to Natural Language Processing (NLP)

## 1. What is NLP?

- **Natural Language Processing (NLP):** A branch of Artificial Intelligence (AI) that enables computers to read, understand, interpret, and generate human language (text and speech).
- NLP lies at the intersection of:
  - **Computer Science:** Programming and processing.
  - **Artificial Intelligence:** Reasoning and intelligence.
  - **Linguistics:** Structure and meaning of language.

### Natural Language vs Formal Language

| Natural Language | Formal Language |
|---|---|
| Evolves naturally among humans. | Designed deliberately. |
| English, Hindi, Tamil. | Python, Logic notation. |
| Can be ambiguous. | Follows defined rules. |

## 2. Why is NLP Needed?

1. **Data Explosion:** More than 80% of enterprise data is unstructured text, such as emails, reviews, reports, and chat logs.
2. **Human-Machine Gap:** Humans communicate using ambiguous, contextual language, whereas machines operate using precise rules.
3. **Manual Processing:** Humans can read approximately 200–300 documents/day, while businesses generate thousands of documents and messages.
4. **Real-Time Processing:** Chatbots and voice assistants require instant language understanding.

### Real-Time NLP Workflow

Speech/Text Input → Intent Detection → Entity Extraction → Response Generation

Example: "Book me a flight to Delhi next Friday."

- Intent: book_flight
- Destination: Delhi
- Date: Next Friday
- Output: Confirm and complete the booking.

## 3. Applications of NLP

| Application | Purpose |
|---|---|
| Machine Translation | Converts text between languages (Google Translate). |
| Virtual Assistants | Understands voice commands (Siri, Alexa). |
| Sentiment Analysis | Identifies opinions and emotions in reviews. |
| Chatbots | Automated customer interaction. |
| Search Engines | Understands queries and ranks results. |
| Spam/Fraud Detection | Filters unwanted emails and messages. |
| Text Summarization | Creates shorter versions of text. |
| Speech Recognition | Converts speech into text. |
| Grammar Correction | Detects and corrects grammatical errors. |

### Key NLP Tasks

1. **Text Classification:** Assigns categories or labels to text.
2. **Named Entity Recognition (NER):** Identifies names of people, places, and organizations.
3. **Sentiment Analysis:** Determines the emotional tone of text.
4. **Machine Translation:** Converts text between languages.
5. **Question Answering:** Generates answers using given context.
6. **Text Summarization:** Condenses text while preserving its meaning.

## 4. Why is Language Difficult for Machines?

Language contains different types of ambiguity.

| Type | Meaning | Example |
|---|---|---|
| Lexical Ambiguity | A word has multiple meanings. | Bank = River bank / Financial bank. |
| Syntactic Ambiguity | A sentence has multiple grammatical interpretations. | I saw the man with a telescope. |
| Referential Ambiguity | Unclear reference of a pronoun. | The trophy didn't fit the suitcase because it was too big. |
| Contextual / Pragmatic Ambiguity | Meaning depends on the situation. | "Can you pass the salt?" is a request. |

### Challenges in NLP

- **Ambiguity:** A sentence or word can have multiple meanings.
- **Contextual Words:** Same word can have different meanings depending on usage.
- **Colloquialisms & Slang:** Expressions such as "piece of cake" have non-literal meanings.
- **Synonyms:** Different words can have similar meanings but different tones.
- **Irony, Sarcasm & Tone:** Intended meaning may differ from literal words.
- **Spelling Errors:** Typos affect text processing.
- **Creativity:** Poems and dialogues may not follow normal grammar rules.

### Open Challenges in NLP

- **Sarcasm & Irony:** Understanding intended meaning opposite to literal words.
- **Low-Resource Languages:** Limited labelled training data.
- **Common-Sense Reasoning:** Understanding implied real-world knowledge.
- **Computational Cost:** Large models require significant computing resources.

## 5. Evolution of NLP

| Era | Period | Main Techniques / Examples |
|---|---|---|
| Rule-Based | 1950s–80s | Handwritten grammar rules, ELIZA chatbot. |
| Statistical | 1990s–2000s | N-grams, HMMs, probabilistic models. |
| Machine Learning | 2000s–2010s | Word2Vec, RNNs, LSTMs. |
| Transformer / LLM | 2017–Present | BERT, GPT, attention-based deep learning. |

## 6. Levels of Linguistic Analysis

NLP processes language through six levels:

1. **Phonology:** Studies sound patterns and pronunciation.
2. **Morphology:** Studies word structure (roots, prefixes, suffixes).
3. **Syntax:** Studies grammar and sentence structure.
4. **Semantics:** Studies literal meaning of words and sentences.
5. **Discourse:** Studies meaning across multiple sentences.
6. **Pragmatics:** Studies meaning in real-world context and intent.

## 7. A Typical NLP Pipeline

A pipeline is a sequence of steps used to process raw text before analysis.

**Flow:**

Tokenization → Stop-word Removal → Stemming / Lemmatization → POS Tagging → Parsing → NER

### Steps

1. **Tokenization:** Splits text into smaller units (words or sentences).

2. **Stop-word Removal:** Removes common words that carry relatively little useful information, such as "is", "the", "are".

3. **Stemming:** Reduces words to their root form by removing prefixes or suffixes. The result may not be a valid dictionary word.

4. **Lemmatization:** Converts words into their meaningful dictionary base form (lemma).

5. **POS Tagging (Part-of-Speech):** Assigns grammatical labels such as noun, verb, adjective, etc.

6. **Parsing:** Analyzes grammatical structure and relationships between words in a sentence.

7. **NER (Named Entity Recognition):** Identifies entities such as people, places, organizations, and dates.

### Example

Input: "The students are running quickly to class."

- Tokens: [The, students, are, running, quickly, to, class]
- Lemmas: [the, student, be, run, quickly, to, class]
- POS: [DT, NNS, VBP, VBG, RB, TO, NN]

## 8. Approaches to NLP

| Approach | Working | Examples |
|---|---|---|
| Rule-Based | Uses manually written linguistic rules and grammar. | Handwritten rules. |
| Statistical | Learns probabilities from large text collections. | N-grams, HMMs, CRFs. |
| Machine Learning | Uses features and labelled data to train classifiers. | Naive Bayes, SVM. |
| Deep Learning | Neural networks learn representations directly from data. | RNN, LSTM, Transformers. |

**Important differences:**

- Rule-Based: Predictable but brittle and difficult to scale.
- Statistical: Uses probabilities to predict language patterns.
- Machine Learning: Learns patterns from labelled training data.
- Deep Learning: Automatically learns complex representations from data.

## 9. Popular NLP Tools & Libraries

| Tool | Main Use |
|---|---|
| NLTK | Python library for teaching and prototyping NLP. |
| spaCy | Fast, production-ready NLP pipelines. |
| Hugging Face Transformers | Pretrained models such as BERT, GPT, T5. |
| Gensim | Topic modelling and word embeddings. |
| Stanford CoreNLP | Java-based linguistic analysis toolkit. |
| TextBlob | Simple API for common NLP tasks. |

---

## Important Topics for Revision

1. Definition and applications of NLP.
2. Why NLP is needed.
3. Different types of language ambiguity.
4. Levels of linguistic analysis.
5. NLP pipeline and its steps.
6. Stemming vs Lemmatization.
7. Evolution and approaches to NLP.
8. NLP challenges and open challenges.
9. Important NLP tools and libraries.