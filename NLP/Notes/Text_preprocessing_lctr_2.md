# Text Preprocessing in NLP

## 1. What is Text Preprocessing?

- **Text Preprocessing:** Process of converting raw, noisy text into clean and structured data that an NLP model can understand.
- Raw text may contain URLs, HTML tags, spelling mistakes, emojis, unnecessary punctuation, and inconsistent casing.

### Why is Preprocessing Needed?

1. Reduces vocabulary size and data sparsity.
2. Removes irrelevant noise.
3. Improves model performance and generalization.
4. Makes text suitable for vectorization (BoW, TF-IDF, embeddings).
5. Ensures consistent representation of words.

## 2. Structured vs Unstructured Text

| Structured Text | Unstructured Text |
|---|---|
| Organized in fixed fields or tables. | Free-form natural language. |
| JSON, CSV, database records. | Reviews, tweets, emails, articles. |
| Format standardization. | Full preprocessing pipeline. |
| Missing values and encoding. | Tokenization, stemming, stopwords. |

## 3. Preprocessing Depends on the Task

| Application | Preprocessing Strategy |
|---|---|
| Sentiment Analysis | Preserve negations, emojis and ! punctuation. |
| Search / Indexing | Lowercasing, stopword removal, stemming. |
| Machine Translation | Preserve word order, case and punctuation. |
| Social Media | Handle slang, hashtags, mentions and emojis. |
| Legal / Medical | Preserve domain-specific terminology. |
| Structured Logs | Format standardization and field parsing. |

**Important:** There is no single correct preprocessing pipeline. It depends on the problem and data.

## 4. Text Preprocessing Steps

### 1. Text Cleaning (Noise Removal)

- Removes unwanted URLs, email addresses, HTML tags and control characters.
- Uses Regular Expressions (Regex) and HTML parsers like BeautifulSoup.
- Also removes extra spaces and line breaks.

Example:
- Before: "<p>Visit https://abc.com</p>"
- After: "Visit"

**Relevant:** Web scraping, emails and HTML-based data.

### 2. Removing Special Characters & Punctuation

- Removes unnecessary symbols, punctuation and special characters.
- Uses Regex and string translation tables.
- Selective removal is important.

Example:
- Before: "Wow!!! #bestday @friend"
- After: "Wow bestday friend"

**Relevant:** Search indexing and topic classification.

**Caution:** Preserve ! and ? for sentiment analysis because they carry emotional information.

### 3. Case Normalization (Lowercasing)

- Converts all text into lowercase to maintain consistency.
- Reduces vocabulary size.
- Python methods: .lower() and .casefold().

Example:
- Before: "I LOVE NLP"
- After: "i love nlp"

**Relevant:** Text classification, clustering and search.

**Caution:** Avoid aggressive lowercasing in NER because capitalization helps identify names and organizations.

### 4. Expanding Contractions

- Converts shortened words into their complete grammatical forms.
- Uses dictionary-based mapping.

Examples:
- don't → do not
- can't → cannot
- it's → it is
- y'know → you know

**Relevant:** Improves consistency and reduces vocabulary fragmentation.

### 5. Handling Emojis & Emoticons

- Converts emojis and emoticons into meaningful text or removes them.
- Uses emoji-to-text libraries and emoticon dictionaries.

Examples:
- 😂 → laughing
- :) → happy
- :( → sad

**Relevant:** Social media and sentiment analysis.

**Caution:** Emojis may carry important emotional information, so avoid blindly removing them.

### 6. Spelling Correction

- Corrects spelling mistakes and non-standard words.
- Common techniques:
  - Edit Distance: Measures the number of edits needed to transform one word into another.
  - Statistical / Contextual Correction: Uses surrounding words to identify the correct spelling.

Tools: SymSpell, pyspellchecker, TextBlob.

Example:
- Before: "I recieved the pakage."
- After: "I received the package."

**Relevant:** Reviews, chats, social media and support tickets.

### 7. Tokenization

- Splits text into smaller units called tokens.
- It is a fundamental step in NLP.

Types:
1. Word Tokenization: Splits text into individual words.
2. Sentence Tokenization: Splits text into sentences.
3. Subword Tokenization: Splits words into smaller units.

Examples of subword algorithms:
- BPE (Byte Pair Encoding)
- WordPiece

Example:
- Input: "I love NLP."
- Output: [I, love, NLP, .]

**Relevant:** Nearly all downstream NLP operations.

### 8. Stop-Word Removal

- Removes commonly occurring words that generally carry less topical information.
- Examples: is, the, at, of, are.
- Uses predefined or custom stop-word lists.

Example:
- Before: [the, movie, that, I, watched, was, good]
- After: [movie, watched, good]

**Relevant:** Search indexing, document classification and dimensionality reduction.

**Caution:** Never blindly remove negation words like not, no and never, especially in sentiment analysis.

### 9. Stemming

- Reduces words to a common root by removing prefixes or suffixes.
- Uses rule-based suffix stripping.
- Output may not be a valid dictionary word.

Example:
- studies → studi
- studying → studi
- caring → car
- happiness → happi

**Algorithms:**
- Porter Stemmer: Classic rule-based stemming algorithm.
- Snowball Stemmer: Improved multilingual successor to Porter.

**Relevant:** Search engines and indexing where speed is important.

### 10. Lemmatization

- Converts words into their meaningful dictionary base form (lemma).
- Uses vocabulary, dictionary information and grammatical context.
- Often uses POS tags to identify the correct form.

Example:
- studies → study
- studying → study
- caring → care
- better → good

**Tool:** WordNet.

**Relevant:** Chatbots, topic labelling and tasks requiring meaningful words.

### Stemming vs Lemmatization

| Stemming | Lemmatization |
|---|---|
| Removes prefixes/suffixes using rules. | Uses dictionary and grammar. |
| May produce invalid words. | Produces meaningful dictionary words. |
| Faster. | Comparatively slower. |
| Less accurate linguistically. | More linguistically accurate. |
| Example: studies → studi | Example: studies → study |

### 11. Handling Numbers & Dates

- Decides whether numbers and dates should be retained, removed or standardized.
- Can replace values with placeholder tokens.

Examples:
- Numbers → <NUM>
- Dates → <DATE>
- Currency → <CURRENCY>

- Date formats can be standardized using ISO 8601.

**Relevant:** Financial, medical and structured text processing.

**Caution:** Do not remove important information such as prices, invoice numbers or medical dosages.

### 12. POS Tagging & Named Entity Recognition (NER)

**A. POS Tagging (Part-of-Speech Tagging)**

- Assigns grammatical categories to each word.
- Identifies nouns, verbs, adjectives, adverbs, etc.

Common tags:
- NN → Noun
- NNP → Proper Noun
- VB → Verb
- JJ → Adjective
- RB → Adverb

**B. Named Entity Recognition (NER)**

- Identifies important real-world entities in text.

Common entities:
- PERSON → Person's name.
- ORG → Organization.
- GPE → Countries, cities and geographical locations.
- DATE → Dates.

Example:

Input: "Barack Obama was born in Hawaii."

NER:
- Barack Obama → PERSON
- Hawaii → GPE

**Relevant:** Information extraction, question answering and search engines.

**Caution:** POS tagging and NER generally require tokenized text with capitalization and punctuation preserved.

---

## 5. Complete Text Preprocessing Pipeline

Typical sequence:
```
Raw Text
   ↓
Text Cleaning
   ↓
Special Character Removal
   ↓
Case Normalization
   ↓
Contraction Expansion
   ↓
Emoji Handling
   ↓
Spelling Correction
   ↓
Tokenization
   ↓
Stop-Word Removal
   ↓
Stemming / Lemmatization
   ↓
Handling Numbers & Dates
   ↓
POS Tagging & NER
   ↓
Clean, Structured Text
```

**Note:** This is a general roadmap, not a mandatory fixed sequence. The actual order and selected steps depend on the task. For example, POS tagging and NER may need to happen before lowercasing.

## 6. Key Takeaways

1. Text preprocessing converts raw text into clean, model-ready input.
2. Structured text mainly requires format standardization.
3. Unstructured text generally requires a complete linguistic preprocessing pipeline.
4. Tokenization is the foundation for most subsequent NLP operations.
5. Stemming is faster but less accurate than lemmatization.
6. Stop-word removal must be task-dependent.
7. POS tagging identifies grammatical categories, whereas NER identifies real-world entities.
8. Always preserve information that is important to the problem.

## 7. Assignment 2 – Data Preprocessing for NLP

**Objective:** Implement, compare and analyze preprocessing techniques on two different datasets.

Requirements:
- Different problem statements.
- Different application domains.
- Different languages (for text datasets).

Example:
- English Sentiment Analysis.
- Hindi Fake News Detection.

## Important Topics for Revision

- Meaning, purpose and benefits of Text Preprocessing.
- Difference between Structured and Unstructured Text.
- How preprocessing depends on the problem statement and data type.
- Text Cleaning: Removing HTML tags, URLs and emails.
- Special Character and Punctuation Removal.
- Case Normalization (Lowercasing).
- Expanding Contractions.
- Handling Emojis and Emoticons.
- Spelling Correction and Edit Distance.
- Tokenization: Word, Sentence and Subword (BPE, WordPiece).
- Stop-Word Removal and its limitations.
- Stemming: Porter and Snowball algorithms.
- Lemmatization and WordNet.
- Difference between Stemming and Lemmatization.
- Handling Numbers and Dates (NUM, DATE, CURRENCY, ISO 8601).
- POS Tagging: Meaning and common POS tags.
- Named Entity Recognition (NER): PERSON, ORG, GPE, DATE.
- Difference between POS Tagging and NER.
- Complete Text Preprocessing Pipeline.
- Important cautions: preserving negations, punctuation, capitalization and domain-specific terms.