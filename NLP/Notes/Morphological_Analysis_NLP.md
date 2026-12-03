# Morphological Analysis in NLP

## 1. What is Morphology?

- **Morphology:** Branch of linguistics that studies the internal structure of words and how words are formed from smaller meaningful units.
- It explains how word parts combine to express grammatical and semantic information.

Examples:
- cats = cat + -s (plural)
- unhappiness = un- + happy + -ness
- walked = walk + -ed (past tense)

## 2. What is Morphological Analysis?

- **Morphological Analysis:** Computational process of identifying the morphemes in a word and recovering its root form along with grammatical features.
- It identifies features such as tense, number, case and person.

Examples:
- running → run + VERB + PROG
- studies → study + VERB + 3sg

### Position in the NLP Pipeline

Morphological Analysis → Syntactic Analysis → Semantic Analysis → Pragmatic Analysis

- Morphological: Analyzes internal word structure.
- Syntactic: Identifies grammatical structure.
- Semantic: Extracts literal meaning.
- Pragmatic: Interprets meaning using real-world context.

### Goals of Morphological Analysis

1. Identify the root or lemma.
2. Extract grammatical features such as tense, number, gender, case and person.
3. Segment words into their constituent morphemes.

### Why is it Important?

- Reduces vocabulary by grouping different word forms under a common root.
- Helps process morphologically rich languages such as Turkish, Finnish, Hindi and Arabic.
- Supports grammatical agreement and accurate parsing.
- Feeds into POS tagging, machine translation, information retrieval and speech synthesis.

## 3. Morphemes – Building Blocks of Words

- **Morpheme:** Smallest meaningful unit of a language that cannot be divided further without losing its meaning.

Example:
- un-believ-able
  - un- = prefix
  - believe = root
  - -able = suffix

### Free vs Bound Morphemes

| Free Morphemes | Bound Morphemes |
|---|---|
| Can stand alone as words. | Cannot stand alone. |
| Carry independent meaning. | Must attach to a base. |
| Examples: book, run, happy. | Examples: -s, -ed, -ing, un-, re-. |

### Types of Affixes

| Affix | Meaning | Example |
|---|---|---|
| Prefix | Added before the root. | un-happy |
| Suffix | Added after the root. | walk-ed |
| Infix | Inserted inside the root. | Common in Tagalog and Khmer. |
| Circumfix | Two parts wrap around the root. | German: ge-...-t |
| Interfix | Linking element between two roots. | speed-o-meter |
| Transfix | Pattern interleaved with root consonants. | Arabic k-t-b pattern |

Example: dis-agree-ment
- dis- = prefix (negation)
- agree = root
- -ment = suffix (converts verb into noun)

## 4. Word Formation Processes

### Common Processes

| Process | Meaning | Example |
|---|---|---|
| Affixation | Adding prefixes or suffixes. | happy → unhappy |
| Compounding | Joining two free morphemes. | tooth + brush → toothbrush |
| Reduplication | Repeating all or part of a root. | bye-bye |
| Blending | Merging parts of two words. | smoke + fog → smog |
| Clipping | Shortening a word. | advertisement → ad |

### Inflectional Morphology

- Modifies a word to express grammatical features without changing its part of speech or creating a new dictionary entry.

Examples:
- walk → walked (present to past tense)
- cat → cats (singular to plural)
- big → bigger (comparative)
- he → him (case change)

### Derivational Morphology

- Creates a new word, often with a different meaning or part of speech, by adding a derivational affix.

Examples:
- happy → happiness (adjective to noun)
- act → actor (verb to noun)
- nation → national (noun to adjective)
- modern → modernize (adjective to verb)

### Inflectional vs Derivational Morphology

| Inflectional | Derivational |
|---|---|
| Expresses grammatical information. | Creates a new word. |
| Usually does not change part of speech. | Often changes part of speech. |
| Example: walk → walked. | Example: happy → happiness. |

### Compounding

- Combines two or more independent free morphemes into one new word.
- Compounds can be written as:
  - Solid: toothbrush
  - Hyphenated: mother-in-law
  - Open: ice cream

**Relevance:** Different compound formats can complicate automatic tokenization and analysis.

## 5. Morphological Analysis Tasks

1. **Segmentation:** Splits a word into its morphemes.
2. **Stemming:** Removes affixes to obtain an approximate root.
3. **Lemmatization:** Converts a word into its dictionary form.
4. **Tagging:** Assigns grammatical features such as tense and number.
5. **Generation:** Produces the correct word form from a lemma and target grammatical features.

## 6. Stemming

- Rule-based process that strips prefixes or suffixes to produce a stem.
- The resulting stem may not be a valid dictionary word.
- It is generally fast and simple.

Examples:
- studies → studi
- running → run
- caring → car (incorrect over-stemming)

### Porter Stemmer Algorithm

Main steps:

1. Step 1: Removes plural, past-tense and gerund suffixes (-sses, -ies, -s, -ed, -ing).
2. Step 2: Converts derivational suffixes into simpler forms (-ational → -ate, -iveness → -ive).
3. Step 3: Further reduces derivational suffixes (-icate → -ic, -ful, -ness removed).
4. Step 4: Removes common suffixes such as -al, -ance, -ence and -ic when conditions are satisfied.
5. Steps 5a/5b: Removes trailing 'e' and handles duplicate consonants.

Example:
- nationalization → national → nation

Each step applies only when minimum length or measure conditions are satisfied.

### Over-Stemming vs Under-Stemming

| Over-Stemming | Under-Stemming |
|---|---|
| Removes too much. | Removes too little. |
| Unrelated words become identical. | Related words remain different. |
| Example: university and universe → univers. | Example: data and datum remain separate. |
| Reduces precision (false matches). | Reduces recall (missed matches). |

**Important:** Stemmer design balances over-stemming and under-stemming.

## 7. Lemmatization

- Converts a word into its canonical dictionary form (lemma).
- Uses vocabulary lookup and grammatical analysis.
- Produces a valid dictionary word, unlike stemming.
- POS context may be required to identify the correct lemma.

Examples:
- better → good
- was → be
- geese → goose

### Stemming vs Lemmatization

| Stemming | Lemmatization |
|---|---|
| Rule-based affix removal. | Dictionary and grammar-based. |
| Faster. | Comparatively slower. |
| Output may not be a real word. | Output is a valid lemma. |
| Ignores POS context. | Uses POS context. |
| Useful in search engines and large-scale IR. | Useful in chatbots, MT and NLU. |

**Selection:** Use stemming when speed is important; use lemmatization when linguistic accuracy is important.

## 8. Morphological Ambiguity

- Occurs when the same word form has more than one valid morphological analysis.
- Sentence context is needed to identify the correct meaning.

Example: 'saw'
- see + PAST → Verb (past tense of see).
- saw + NOUN → A cutting tool.

## 9. Challenges in Morphological Analysis

1. **Irregular Forms:** Words such as go/went, good/better and child/children cannot be handled using simple affix rules.
2. **Productivity vs Exceptions:** General rules may work for most words but still have exceptions.
3. **Out-of-Vocabulary Words:** New words, loanwords and spelling mistakes may not exist in a fixed lexicon.
4. **Resource Scarcity:** Robust analyzers are available for only a limited number of well-resourced languages.

## 10. Applications of Morphological Analysis

| Application | Use |
|---|---|
| Machine Translation | Handles differences in inflection between languages. |
| Information Retrieval | Matches words with the same root but different forms. |
| Spell Checking | Validates word forms and affix combinations. |
| Text-to-Speech | Helps determine pronunciation and stress. |
| Question Answering | Matches question and passage words despite inflection. |
| Text Classification | Reduces feature space by grouping inflectional variants. |

## 11. Libraries & Toolkits

| Tool | Approach | Typical Use |
|---|---|---|
| NLTK (Porter/Snowball/Lancaster) | Rule-based stemming | Teaching, prototyping and English IR |
| spaCy | Statistical/neural lemmatizer | Production NLP pipelines |
| HFST / Xerox FST | Finite-state transducers | Rule-based analyzers for many languages |
| Morfessor | Unsupervised segmentation | Low-resource, agglutinative languages |
| Stanford CoreNLP / Stanza | Statistical and neural | Multilingual tagging and lemmatization |
| SentencePiece / BPE | Subword tokenization | Preprocessing for large language models |

## 12. Key Takeaways

1. Morphology studies the internal structure and formation of words.
2. A morpheme is the smallest meaningful unit of a word.
3. Free morphemes can stand alone; bound morphemes cannot.
4. Inflectional morphology expresses grammatical features, while derivational morphology creates new words.
5. Stemming is fast but may produce invalid words.
6. Lemmatization uses vocabulary and grammar to produce valid dictionary forms.
7. Morphological ambiguity requires sentence context.
8. Morphological analysis improves downstream NLP tasks such as tagging, parsing, translation and retrieval.

## Important Topics for Revision

- Definition and importance of Morphology and Morphological Analysis.
- Position of Morphological Analysis in the NLP pipeline.
- Goals and applications of Morphological Analysis.
- Morpheme and its examples.
- Free vs Bound Morphemes.
- Types of Affixes: Prefix, Suffix, Infix, Circumfix, Interfix and Transfix.
- Word Formation Processes: Affixation, Compounding, Reduplication, Blending and Clipping.
- Inflectional vs Derivational Morphology.
- Morphological Analysis Task Family: Segmentation, Stemming, Lemmatization, Tagging and Generation.
- Stemming and Porter Stemmer Algorithm (all steps).
- Porter Stemmer walkthrough: nationalization → national → nation.
- Over-Stemming vs Under-Stemming and their effects on precision and recall.
- Lemmatization with examples of irregular forms.
- Stemming vs Lemmatization.
- Morphological Ambiguity with the example 'saw'.
- Challenges: Irregular Forms, Exceptions, OOV Words and Resource Scarcity.
- Applications and Libraries/Toolkits used in Morphological Analysis.