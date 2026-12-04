# ✅ NLP End-Semester Master Checklist

## PART 1 — WHICH PDF TO STUDY FIRST → LAST

- [x] 1. Introduction_to_NLP__2__pptx.pdf (start here: definitions, challenges, history, pipeline)
- [x] 2. Text_preprocessing_lctr_2_pptx.pdf (the 12 cleaning/normalization steps)
- [x] 3. Morphological_Analysis_NLP.pdf (word structure, stemming, lemmatization)
- [x] 4. NLP_Day2_NGrams_POS_WordNet_pptx.pdf (n-grams, smoothing, POS tagging, HMM, Viterbi, WordNet intro)
- [x] 5. Conditional_Random_Fields__-__Repaired.pdf (builds on POS tagging, HMM and Viterbi from file 4)
- [x] 6. WordNet_and_Variants_pptx.pdf (builds on the WordNet intro in file 4; similarity numericals, Lesk, SentiWordNet)
- [x] 7. 1_Parsing_and_Semantic_Analysis.pdf (CFG, CKY, PCFG, dependency parsing, logic, lambda calculus)
- [ ] 8. 2_Distributional_Semantics_Embeddings_Classification_Sequence_Models.pdf (vectors, word2vec, classifiers, RNN/LSTM, Transformer; the heaviest file)
- [ ] 9. Evaluation_Matrices.pdf (metrics; do it before file 10 because file 10 uses P/R/F1 and Kappa)
- [ ] 10. 3_NLP_Applications_and_Ethical_Considerations.pdf (applications, project workflow, bias and fairness)

Tip: if short on time, files 7 and 8 carry the most numericals. Files 4, 5, 6 and 9 are easy marks if you practise the calculations.

---

## PART 2 — TOPIC CHECKLIST (IN STUDY ORDER)

### UNIT 1 — Introduction to NLP
Source: Introduction_to_NLP__2__pptx.pdf

**1.1 What is NLP**
- [ ] Definition of NLP (read, understand, interpret, generate language in text and speech)
- [ ] NLP as the intersection of Computer Science, AI and Linguistics
- [ ] Natural language vs formal language (English/Hindi/Tamil vs Python/logic notation)
- [ ] Natural language (ambiguous, contextual, evolving) vs machine logic (precise, structured, rule-driven)
- [ ] Ambiguity example: "I saw the man on the hill with a telescope"

**1.2 Why NLP is needed**
- [ ] Data explosion: 80%+ of enterprise data is unstructured text; sources (social, business documents, web, speech)
- [ ] Humans communicate (ambiguous, context-dependent, evolving, implicit) vs machines operate (precise, structured, rule-consistent, explicit)
- [ ] Manual processing does not scale (documents/day vs tickets/day vs social posts/day)
- [ ] Real-time systems: speech/text input → intent detection → entity extraction → response generation (flight booking example)
- [ ] Summary points: translation, search, summarization and sentiment analysis depend on NLP

**1.3 Applications and tasks**
- [ ] Real-world applications: contextual ads, email spam/smart reply, social media moderation, search engines, chatbots
- [ ] More applications: machine translation, virtual assistants, sentiment analysis, summarization, speech recognition, grammar correction, spam/fraud detection
- [ ] Key NLP tasks: text classification, NER, sentiment analysis, machine translation, question answering, text summarization

**1.4 Why language is hard**
- [ ] Lexical ambiguity (bank), syntactic ambiguity (telescope), referential ambiguity (trophy/suitcase "it"), pragmatic ambiguity ("Can you pass the salt?")
- [ ] Challenges: contextual words, colloquialisms/slang, synonyms, irony/sarcasm/tone, spelling errors, creativity
- [ ] Open challenges: sarcasm and irony, low-resource languages, common-sense reasoning, computational cost

**1.5 History, levels and pipeline**
- [ ] Evolution: Rule-based (1950s–80s, ELIZA) → Statistical (1990s–2000s, n-grams, HMMs) → Machine learning (2010s, Word2Vec, RNN, LSTM) → Transformer/LLM (2017–present, BERT, GPT)
- [ ] Approaches: rule-based, statistical (n-grams, HMM, CRF), ML (Naive Bayes, SVM), deep learning (RNN, LSTM, Transformers); pros and cons of each
- [ ] Levels of linguistic analysis: phonology, morphology, syntax, semantics, discourse, pragmatics
- [ ] Typical pipeline: tokenization → stop-word removal → stemming/lemmatization → POS tagging → parsing → NER (with the worked example sentence)
- [ ] Tools: NLTK, spaCy, Hugging Face Transformers, Gensim, Stanford CoreNLP, TextBlob (what each is for)
- [ ] Assignment 1: NLP landscape from 1960s to 2026 (history of NLP)

---

### UNIT 2 — Text Preprocessing
Source: Text_preprocessing_lctr_2_pptx.pdf

**2.1 Foundations**
- [ ] Why preprocess (garbage in, garbage out): smaller vocabulary, less noise, better generalization, needed for BoW/TF-IDF/embeddings
- [ ] Structured vs unstructured text and the different preprocessing focus of each
- [ ] Preprocessing depends on problem and data (table): sentiment, search/indexing, machine translation, structured logs, social media, legal/medical

**2.2 The 12 preprocessing steps (know: what, how, when to use, caution for each)**
- [ ] 1. Text cleaning (HTML/URL/email removal, regex, BeautifulSoup, whitespace)
- [ ] 2. Removing special characters and punctuation (caution: "!" and "?" matter in sentiment)
- [ ] 3. Case normalization / lowercasing (caution: NER needs capitalization)
- [ ] 4. Expanding contractions (dictionary-based; informal forms like gonna, y'know)
- [ ] 5. Handling emojis and emoticons (convert to text vs strip)
- [ ] 6. Spelling correction (edit-distance tools such as SymSpell; risk with jargon and proper nouns)
- [ ] 7. Tokenization (word, sentence, subword BPE/WordPiece; why whitespace splitting fails)
- [ ] 8. Stop-word removal (custom lists; caution: removing "not", "no" flips sentiment)
- [ ] 9. Stemming (Porter, Snowball; outputs like studi, happi)
- [ ] 10. Lemmatization (WordNet + POS; studies/studying → study, better → good)
- [ ] 11. Handling numbers and dates (placeholder tokens NUM/DATE/CURRENCY, ISO 8601)
- [ ] 12. POS tagging and NER as enrichment (run before aggressive lowercasing/cleaning)
- [ ] Correct order of the pipeline and why (cleaning first, POS/NER before lowercasing)
- [ ] Assignment 2: preprocessing on two datasets (different problem, domain, language); know the example dataset pairs

---

### UNIT 3 — Morphological Analysis
Source: Morphological_Analysis_NLP.pdf

**3.1 Foundations**
- [ ] NLP pipeline: morphological → syntactic → semantic → pragmatic analysis
- [ ] Why morphology matters (feeds POS tagging, parsing, MT, IR, speech synthesis)
- [ ] Definitions: morphology vs morphological analysis (example outputs like running → run + VERB + PROG)
- [ ] Goals: identify root/lemma, extract grammatical features, segment morphemes
- [ ] Motivation: vocabulary reduction, morphologically rich languages (Turkish, Finnish, Hindi, Arabic), agreement and grammar

**3.2 Building blocks**
- [ ] Morpheme (smallest meaningful unit); example un-believ-able
- [ ] Free vs bound morphemes
- [ ] Types of affixes: prefix, suffix, infix, circumfix, interfix, transfix (with examples)
- [ ] Prefix and suffix in action (dis-agree-ment)

**3.3 Word formation**
- [ ] Processes: affixation, compounding, reduplication, blending, clipping
- [ ] Inflectional morphology (tense, number, case; no change of POS) with examples
- [ ] Derivational morphology (creates new word, often new POS) with examples
- [ ] Inflection vs derivation comparison
- [ ] Compounding: solid, hyphenated, open forms and the tokenization problem

**3.4 Morphological analysis in practice**
- [ ] Task family: segmentation, stemming, lemmatization, tagging, generation
- [ ] Stemming (heuristic suffix stripping; studies → studi; caring → car is an error)
- [ ] Porter Stemmer steps 1 to 5b and the measure/minimum-length condition
- [ ] Porter walkthrough: nationalization → national → nation
- [ ] Over-stemming (university/universe → univers; hurts precision) vs under-stemming (data/datum; hurts recall)
- [ ] Lemmatization (dictionary + POS; better → good, was → be, geese → goose)
- [ ] Stemming vs lemmatization: speed vs accuracy, best-use cases

**3.5 Challenges, applications, tools**
- [ ] Morphological ambiguity (saw = see+PAST or saw+NOUN)
- [ ] Challenges: irregular forms, productivity vs exceptions, out-of-vocabulary words, resource scarcity
- [ ] Applications: MT, IR, spell checking, text-to-speech, QA, text classification
- [ ] Tools: NLTK (Porter/Snowball/Lancaster), spaCy, HFST/Xerox FST, Morfessor, Stanford CoreNLP/Stanza, SentencePiece/BPE

---

### UNIT 4 — N-Grams, POS Tagging and Viterbi
Source: NLP_Day2_NGrams_POS_WordNet_pptx.pdf (slides 1 to 15)

**4.1 N-grams**
- [ ] Unigram, bigram, trigram definitions with the example sentence
- [ ] MLE bigram probability: P(wn | wn-1) = count(wn-1, wn) / count(wn-1) (NUMERICAL: data drives = 6/10 = 0.6)
- [ ] Applications: text representation (bag of n-grams, spam signals), language modeling, spelling correction
- [ ] Spelling correction with n-grams: candidates by edit distance, score with bigram/trigram LM, pick the highest (peace → piece of cake)
- [ ] Edit (Levenshtein) distance: insertion, deletion, substitution (NUMERICAL: helo → hello, recieve → receive)
- [ ] Challenges: data sparsity and corpus dependency, zero probability
- [ ] Smoothing: Laplace (add-one), add-k, back-off (Katz), interpolation

**4.2 Part-of-speech tagging**
- [ ] POS tagging definition and tag meanings (DT, JJ, NN, VBZ, IN, VBG, VBD, RB ...) with the fox example
- [ ] Three approaches: rule-based, statistical (HMM, MaxEnt, CRF), neural (BiLSTM, BERT)
- [ ] Rule-based tagging: example rules R1 to R4, strengths and weaknesses
- [ ] HMM tagger: states, transition probabilities, emission probabilities, initial probabilities
- [ ] Viterbi decoding: dynamic programming, best partial path per state, example Time/NN flies/VBZ fast/RB
- [ ] Viterbi for spelling correction (5 steps: input, candidates, transition + observation probabilities, Viterbi scores, trace back)

---

### UNIT 5 — Conditional Random Fields (CRF)
Source: Conditional_Random_Fields__-__Repaired.pdf

- [ ] Motivation: structured prediction (labels predicted jointly, not token by token)
- [ ] Generative (HMM, models P(x, y)) vs discriminative (CRF, models P(y | x))
- [ ] Why CRFs allow arbitrary overlapping features (no independence assumption)
- [ ] Linear-chain CRF structure: undirected edges, global conditioning on x, whole-sequence scoring
- [ ] Probability formula: P(y|x) = (1/Z(x)) exp( sum over t, sum over k of lambda_k * f_k(y_t-1, y_t, x, t) )
- [ ] Meaning of f_k (feature function), lambda_k (weight), Z(x) (partition function)
- [ ] Feature functions table f1 to f5 and what each captures
- [ ] Worked example "Time flies" (NUMERICAL): the 4 sequences NN, NV, VN, VV; scores 44.7, 665.1, 16.4, 33.1; Z(x) about 759.4; P(N,V) = 87.6%
- [ ] Z(x) computed by the forward algorithm, not brute force
- [ ] Inference: Viterbi (backpointers, O(n times |tags|^2) time)
- [ ] Training (named in the slide agenda): forward-backward and gradient ascent (know at definition level; slides do not detail it)
- [ ] Applications: NER, POS tagging, chunking, bioinformatics, information extraction, image segmentation
- [ ] BiLSTM-CRF hybrids (named in the agenda)
- [ ] CRF vs HMM vs logistic regression comparison (own summary)

---

### UNIT 6 — WordNet and Its Variants
Sources: NLP_Day2_NGrams_POS_WordNet_pptx.pdf (slides 16 to 20) and WordNet_and_Variants_pptx.pdf

**6.1 Basics (Day 2 slides, then the WordNet_and_Variants file)**
- [ ] Lexical resources: definition, categories (lexical-semantic networks, sentiment lexicons, commonsense graphs, frame/role resources)
- [ ] Why lexical resources still matter in the LLM era
- [ ] WordNet: origin (Princeton, George A. Miller, 1985), version 3.1, free licence
- [ ] Synset: lemmas, gloss, examples, synset ID; polysemy; the "car" synset example
- [ ] Relations: hypernymy, hyponymy, meronymy, holonymy, antonymy, troponymy, entailment (with POS applicability)
- [ ] WordNet 3.1 statistics (noun, verb, adjective, adverb counts; total about 117,659 synsets)
- [ ] WordNet as a graph G = (V, E): DAG, depth, path length, Lowest Common Subsumer (LCS)
- [ ] What WordNet enables: WSD, semantic similarity, ontology building, knowledge graph integration

**6.2 Semantic similarity (NUMERICAL, use the dog / wolf / cat taxonomy)**
- [ ] Taxonomy fragment: entity (0), animal (1), canine/feline (2), dog/wolf/cat (3); depth, path and LCS tables
- [ ] Path similarity = 1 / (pathlen + 1) (dog-wolf 0.333, dog-cat 0.200)
- [ ] Wu-Palmer = 2 x depth(LCS) / (depth(c1) + depth(c2)) (dog-wolf 0.667, dog-cat 0.333)
- [ ] Leacock-Chodorow = -log(pathlen / 2D), D = max depth (dog-wolf 1.099, dog-cat 0.405)
- [ ] Information content: IC(c) = -log P(c)
- [ ] Resnik = IC(LCS)
- [ ] Lin = 2 x IC(LCS) / (IC(c1) + IC(c2)) (dog-cat 0.271)
- [ ] Jiang-Conrath distance = IC(c1) + IC(c2) - 2 x IC(LCS); similarity = 1/distance (dog-cat 10.20 and 0.098)
- [ ] Comparison table: edge-counting vs IC-based, corpus needed, depth sensitivity
- [ ] Gloss-based similarity: Lesk, extended gloss overlap (Banerjee and Pedersen)

**6.3 Word Sense Disambiguation (WSD)**
- [ ] WSD problem and the "bank" senses (bank#n#1, #2, #9)
- [ ] Families: knowledge-based, supervised (SemCor), unsupervised/embedding-based
- [ ] Original Lesk vs Simplified Lesk; score = overlap of gloss and context; argmax
- [ ] Simplified Lesk (NUMERICAL): "I went to the bank to deposit cash" → bank#n#1, score 1 vs 0
- [ ] Graph-based WSD: build subgraph of candidate synsets, run centrality (Personalized PageRank, degree centrality, SSI), pick the highest-scoring synset
- [ ] Graph centrality uses beyond WSD: keyword extraction, summarization, information retrieval

**6.4 Uses and limits**
- [ ] Modern uses: query expansion, knowledge-enhanced LLMs (SenseBERT, KnowBERT), embedding retrofitting, text simplification, MT, ontology building, QA, chatbots
- [ ] Limitations: static/manual, English-centric, no sentiment/commonsense, fine-grained senses, sparse named entities and multi-word expressions, fixed relations

**6.5 Variants**
- [ ] SentiWordNet: Pos, Neg, Obj scores (sum to 1); how it was built; example entries
- [ ] SentiWordNet (NUMERICAL): "The movie was good, but the ending was disappointing" → 0.750 - 0.625 = +0.125; negation handling
- [ ] Hindi WordNet and IndoWordNet: CFILT IIT Bombay, expansion approach, 18+ languages, Hindi as pivot
- [ ] SenticNet: concept-level sentiment, polarity in [-1, +1], four sentic dimensions, AffectiveSpace
- [ ] ConceptNet: commonsense graph, 30+ relation types, weighted edges, Numberbatch embeddings
- [ ] Side-by-side comparison table of the five resources
- [ ] Other resources: FrameNet, PropBank, VerbNet, BabelNet, EuroWordNet, ATOMIC
- [ ] Skim the reference list (Miller 1995, Wu-Palmer 1994, Resnik 1995, Lin 1998, Lesk 1986, etc.)

---

### UNIT 7 — Parsing and Semantic Analysis
Source: 1_Parsing_and_Semantic_Analysis.pdf

**7.1 Syntax and grammars**
- [ ] Parsing: input, output, search vs disambiguation problem
- [ ] Constituency and tests (substitution, movement, coordination, fragment answer)
- [ ] Phrase-structure rules (S → NP VP etc.)
- [ ] Context-free grammar G = (N, Sigma, R, S) and derivations; the small grammar and leftmost derivation
- [ ] Ambiguity and Catalan numbers (NUMERICAL: C4 = 14, C5 = 42; Cn = C(2n, n) / (n+1))
- [ ] PP attachment ambiguity (noun vs verb attachment)
- [ ] Dependency structure: head → dependent, labelled relations (nsubj, dobj, det, prep, pobj), projectivity, example "The boy put the tortoise on the rug"

**7.2 Parsing algorithms**
- [ ] Top-down vs bottom-up (left recursion problem; wasted trees)
- [ ] Shift-reduce parsing with stack/buffer (trace the 8-step example)
- [ ] Dynamic programming and charts; repeated work in backtracking
- [ ] Chomsky Normal Form and conversion (remove epsilon/unary rules, binarize, pre-terminals)
- [ ] CKY algorithm (NUMERICAL: fill the chart for "Factory payrolls fell in September"); complexity O(n^3 |G|), space O(n^2 |N|)

**7.3 Probabilistic parsing**
- [ ] PCFG definition; rules sum to 1 per left-hand side
- [ ] P(T), P(w), best parse; MLE from a treebank (NUMERICAL: NP → NP PP 0.25, NP → DT NN 0.45, NP → N 0.30)
- [ ] PCFG parse probabilities (NUMERICAL: P(t1) = 0.0009072, P(t2) = 0.0006804, P(w) = 0.0015876)
- [ ] Viterbi CKY, inside probability, log probabilities (NUMERICAL: "astronomers saw stars with ears")
- [ ] PARSEVAL: precision, recall, F1 (NUMERICAL: 7/9, 7/10, F1 = 0.737)
- [ ] Penn Treebank (about 1M words WSJ); PCFG about 70 to 75 F1 vs lexicalized/neural over 90
- [ ] PP attachment likelihood ratio LR = P(p|v) / P(p|n1) (NUMERICAL: "breached an agreement with NASA" = 0.13, noun attach)
- [ ] The failure case (venture with Maserati: LR = 1.10 predicts verb but noun is correct); right association 55 to 67%
- [ ] Limits of PCFGs: ignore words; lexicalization, parent annotation, neural span scoring; garden-path sentences

**7.4 Semantic analysis**
- [ ] Meaning representation requirements: verifiability, unambiguity, canonical form, inference, expressiveness; targets (FOL, SQL, robot commands)
- [ ] First-order logic: constants, variables, predicates, connectives, quantifiers; the English-to-FOL table (exists pairs with AND, forall pairs with implies)
- [ ] Truth in a model M = (D, I) (NUMERICAL: love(j, m), quantifier order examples)
- [ ] Quantifier scope ambiguity: "Every man loves a woman" two readings; scope in two models (NUMERICAL)
- [ ] Compositionality (Frege), syntax-driven semantics, Montague
- [ ] Lambda calculus: abstraction, application, beta-reduction, alpha-conversion, currying (NUMERICAL: beta-reduction examples)
- [ ] "John loves Mary" derivation (NUMERICAL: V, VP, S semantics)
- [ ] Quantified noun phrases: types e and t, every/a/no lambda terms, type raising (NUMERICAL: "Every man walks")
- [ ] Scope ambiguity derivation for "Every man loves some woman"
- [ ] Conjunction and negation in lambda terms; intensional logic and tense (awareness level)
- [ ] Semantic parsing: SQL, robot actions, assistant commands, logic; training with CCG or seq2seq; exact match vs denotation accuracy

---

### UNIT 8 — Distributional Semantics, Embeddings, Classification, Sequence Models
Source: 2_Distributional_Semantics_Embeddings_Classification_Sequence_Models.pdf

**8.1 Word meaning and vector semantics**
- [ ] Lemma/senses, synonymy, similarity vs relatedness, antonymy, connotation (valence, arousal, dominance)
- [ ] Distributional hypothesis (Firth; ongchoi example); one-hot vectors are orthogonal
- [ ] Term-document matrix; document vectors and word vectors; retrieval
- [ ] Word-word matrix (window +/-4), sparse long vectors; short vs long windows
- [ ] Cosine similarity: dot product, vector length (NUMERICAL: cherry/digital/information, 0.018 vs 0.996)
- [ ] Cosine ignores vector length
- [ ] TF-IDF: tf = log10(count + 1), idf = log10(N/df), weight = tf x idf (NUMERICAL: battle, fool, good with N = 37)
- [ ] PMI and PPMI; bias to rare events; context smoothing with alpha = 0.75 (NUMERICAL: PMI = 2.32 and -2)

**8.2 Dense embeddings**
- [ ] Why dense vectors (50 to 1000 dims) beat sparse counts
- [ ] SVD / rank-k approximation (X = Uk Sigma_k Vk^T); size reduction example (4 x 10^8 → 6 x 10^6)
- [ ] Word2vec skip-gram: objective, likelihood, loss J(theta), two vectors per word; CBOW
- [ ] Softmax prediction P(o|c) and gradient (NUMERICAL: scores 2.0, 1.0, 0.1 → 0.659, 0.242, 0.099; loss 0.417)
- [ ] Skip-gram with negative sampling: sigmoid, noise distribution count^0.75, choice of k (NUMERICAL: loss 1.414)
- [ ] SGNS gradient step (NUMERICAL: updated w = (0.571, 0.505))
- [ ] GloVe: co-occurrence objective, weighting f(x), final vector w + w~; static vs contextual vectors
- [ ] Analogies: argmax cosine of (b - a + a*) (NUMERICAL: king - man + woman → queen, cos 0.9997)
- [ ] Evaluating vectors: intrinsic (WordSim-353, SimLex-999, Spearman rho; NUMERICAL rho = 0.8) vs extrinsic

**8.3 Text classification**
- [ ] Naive Bayes: bag of words, log-space scoring, add-one smoothing (NUMERICAL: "predictable with no fun" → P(-|d) = 0.65)
- [ ] Logistic regression: sigmoid, cross-entropy loss, gradient, update rule, softmax for multiclass (NUMERICAL: z = 2.2, y-hat = 0.900, new weights)
- [ ] Precision, recall, F1, accuracy, macro vs micro averaging (NUMERICAL: TP 40, FN 20, FP 10, TN 130)

**8.4 Language models and sequence models**
- [ ] N-gram LM: chain rule, Markov assumption, bigram MLE, add-one smoothing, interpolation/backoff/Kneser-Ney
- [ ] Bigram model example (NUMERICAL: sentence probability 1/9; add-one P(ham | I) = 0.071)
- [ ] Perplexity: definition, link to cross-entropy, branching factor (NUMERICAL: 1.73; uniform digits = 10; e^3.0 = 20.1)
- [ ] RNN equations, same weights at each step, loss, BPTT
- [ ] Vanishing and exploding gradients, gradient clipping (NUMERICAL: 0.8^10, 0.8^50, 1.5^10)
- [ ] LSTM: forget/input/output gates, cell state equations; GRU; bidirectional RNN
- [ ] Attention: queries/keys/values, scaled dot-product, why scale by sqrt(dk) (NUMERICAL: output (1.462, 1.076))
- [ ] Transformer: multi-head attention, feed-forward network, residual + layer norm, positional encoding (NUMERICAL: PE values), causal mask
- [ ] BERT-base parameter count (NUMERICAL: about 108 M to 110 M); GPT-3 about 175 B
- [ ] Byte-Pair Encoding (NUMERICAL: merges es, est, est_, lo, low); GPT uses BPE, BERT uses WordPiece
- [ ] Pretraining architectures: encoder (BERT), encoder-decoder (T5), decoder (GPT); the comparison table
- [ ] BERT masked LM (15% rule: 80% MASK / 10% random / 10% unchanged)
- [ ] Scaling: in-context learning (zero/one/few-shot), power-law scaling, compute C = 6ND (NUMERICAL: 3.15 x 10^23 FLOPs), compute-optimal about 20 tokens per parameter

---

### UNIT 9 — Evaluation Metrics in NLP
Source: Evaluation_Matrices.pdf

- [ ] Confusion matrix: TP, FP, FN, TN (NUMERICAL: the 10-text sentiment example, TP 3, FN 2, FP 1, TN 4)
- [ ] Accuracy: formula, advantages, 10-email example (70%)
- [ ] Why accuracy misleads on imbalanced data (950/50 spam example gives 95% yet detects nothing)
- [ ] Precision (quality) and recall (coverage); (NUMERICAL: TP 15, FN 5, FP 0, TN 80)
- [ ] F-measure (F1): harmonic mean; example precision 1.0 and recall 0.75
- [ ] ROUGE: ROUGE-N, ROUGE-L (LCS), ROUGE-W, ROUGE-S; uses (summarization, MT, dialogue, paraphrase); example "The cat sat on the mat" vs "The cat sat on a mat"
- [ ] BLEU: modified n-gram precision with clipping, brevity penalty, BLEU-1/2/4 (NUMERICAL: "The cat is on the mat" vs "The cat the cat on the mat", BP = 1)
- [ ] BLEU strengths and limitations
- [ ] BLEU vs ROUGE comparison table
- [ ] METEOR: exact + stem + synonym (WordNet) alignment, recall-weighted F, fragmentation penalty; cat/sits/rug example
- [ ] MRR: first correct answer rank; (NUMERICAL: ranks 3, 1, not found → (0.333 + 1 + 0) / 3)
- [ ] Cohen's Kappa: purpose, interpretation table, (NUMERICAL: 100 items, kappa = 0.70), when it is needed
- [ ] Summary table: which metric for which task (classification, sequence labeling, MT/summarization, QA/retrieval, BERTScore)
- [ ] Also practise related evaluation items from other notes: PARSEVAL F1 (Unit 7), perplexity (Unit 8), Spearman rho (Unit 8)

---

### UNIT 10 — NLP Applications and Ethical Considerations
Source: 3_NLP_Applications_and_Ethical_Considerations.pdf

**10.1 Applications**
- [ ] What an NLP application is: core tasks vs application tasks; possible outcomes (paper, shared task, dataset, product)
- [ ] Dimensions of an application: domain, dataset, NLP formulation
- [ ] Education: grammatical error correction, student engagement (RoomReader)
- [ ] Literature: Mahabharata analysis, RELiC
- [ ] Medicine: flu surveillance from tweets, medical summarization
- [ ] COVID-19: COVIDLies, Real World Worry Dataset
- [ ] Law and social good: legal judgment prediction, flood monitoring, fake news, Hindi-English hate speech, meeting summarization

**10.2 Building an application**
- [ ] Workflow: concept → data → approach → evaluation/deployment
- [ ] Data questions: existing datasets, privacy, consent, inter-annotator agreement
- [ ] Case study: predicting drunk-texting (labels by distant supervision, datasets 1 and 2, n-gram + stylistic features, SVM; human 68.8% vs classifier 64%)
- [ ] Majority-class baseline (NUMERICAL: 76.2% and 69.9%)
- [ ] Precision/recall/F1 on the minority class (NUMERICAL: P 0.720, R 0.739, F1 0.730, accuracy 0.835)
- [ ] Cohen's kappa (NUMERICAL: 0.70)
- [ ] Confidence intervals for accuracy (NUMERICAL: [0.573, 0.707] for n = 200); McNemar's test and paired bootstrap
- [ ] Cost-sensitive evaluation (NUMERICAL: costs 250 vs 420; threshold 1/11)

**10.3 Ethics and bias**
- [ ] Language technology and people; legal vs ethical; topics (privacy, bias, dual use, misinformation, toxicity, unequal access, environmental cost)
- [ ] Questions to ask about a system; dual use
- [ ] Aggregate accuracy hides disparity (NUMERICAL: 0.915 overall vs 60% on group 2)
- [ ] Case study: sexual orientation from faces (Wang and Kosinski) and its ethical questions
- [ ] Privacy and sensitive attributes; "public is not consented"; anonymization limits; training-data leakage
- [ ] Sources of bias: cognitive biases (System 1/2, confirmation, in-group, halo, implicit), microaggressions; data and model biases (historical, reporting, sampling, annotator)
- [ ] Bias in word embeddings: Bolukbasi analogy, bias(w) = cos(w, she) - cos(w, he) (NUMERICAL: nurse +0.21), Garg et al.
- [ ] WEAT effect size (NUMERICAL: d = -1.77)
- [ ] Debiasing by projection (NUMERICAL: (3,4) → (3,0)); equalize pairs; Gonen and Goldberg limitation
- [ ] Bias in applications: sentiment, MT, dialogue (Lee Luda), image search
- [ ] Veiled toxicity (NUMERICAL: veiled recall 1.2%, mean recall 0.660)
- [ ] Fairness metrics (NUMERICAL): demographic parity, equal opportunity, equalized odds, predictive parity; impossibility with different base rates
- [ ] Mitigation: data, models, evaluation, interpretability, monitoring
- [ ] Misinformation and the technological divide (low-resource languages, code-mixing)
- [ ] Pre-release ethics checklist (7 points)

---

### UNIT 11 — Applications Not Covered in the Class PDFs (Syllabus Only)
Sources: syllabus, textbook, and the links you were given (partial help from Units 2, 6.5, 9 and 10)

**11.1 Sentiment analysis and opinion mining**
- [ ] Definition, levels (document, sentence, aspect), polarity and subjectivity
- [ ] Lexicon-based approaches (SentiWordNet scoring from Unit 6.5, VADER, SenticNet)
- [ ] Machine learning methods without deep learning (Naive Bayes, SVM, logistic regression on BoW/TF-IDF)
- [ ] Dealing with negation (scope detection, flipping polarity) and intensifiers (very, extremely) (NUMERICAL: score one sentence by hand)
- [ ] Applications in social media and customer feedback (reviews, tweets, support tickets)

**11.2 Information extraction**
- [ ] IE pipeline and goals (structured facts from free text)
- [ ] Named Entity Recognition (NER): entity types, BIO tagging, CRF-based NER (link Unit 5)
- [ ] Relation extraction: pattern-based, supervised, distant supervision (awareness level)
- [ ] Rule-based vs statistical methods for IE: strengths, weaknesses
- [ ] Evaluation of IE systems: precision, recall, F1 at entity/relation level (NUMERICAL: one example)

**11.3 Text summarization**
- [ ] Extractive vs abstractive summarization
- [ ] Frequency-based extractive methods (word frequency, sentence scoring) (NUMERICAL: score sentences by hand)
- [ ] TextRank: sentence graph, similarity edges, PageRank-style iteration (link graph centrality in Unit 6.3) (NUMERICAL: one iteration)
- [ ] Evaluation of summaries: ROUGE-N, ROUGE-L (Unit 9)

**11.4 Ethics extras (beyond Unit 10)**
- [ ] Bias in language resources: gender, racial and cultural bias (Unit 10.3 covers this well)
- [ ] Ethical considerations in data collection and model deployment (Unit 10.2 and 10.3)
- [ ] Privacy concerns and data protection (consent, anonymization limits; add data protection laws from your textbook or links)
- [ ] Guidelines for responsible NLP development (Unit 10 pre-release checklist, 7 points)

**11.5 Course wrap-up**
- [ ] Student project presentations (prepare your project slides and demo)
- [ ] Feedback and discussion
- [ ] Review of key concepts (use Part 5 revision pass)
- [ ] Future directions in NLP (LLMs, low-resource languages, multimodal NLP, efficiency, ethics; match your Assignment 1 conclusions)

---

## PART 3 — NUMERICALS PRACTICE CHECKLIST (SOLVE BY HAND)

- [ ] MLE bigram probability and add-one smoothing (Units 4 and 8)
- [ ] Edit distance (Unit 4)
- [ ] CRF scoring and normalization for "Time flies" (Unit 5)
- [ ] Path, Wu-Palmer, Leacock-Chodorow similarity (Unit 6)
- [ ] Resnik, Lin, Jiang-Conrath similarity (Unit 6)
- [ ] Simplified Lesk overlap (Unit 6)
- [ ] SentiWordNet sentence score (Unit 6)
- [ ] CKY chart and Viterbi CKY (Unit 7)
- [ ] PCFG tree probabilities and rule estimation (Unit 7)
- [ ] PARSEVAL P/R/F1 and PP-attachment likelihood ratio (Unit 7)
- [ ] FOL translation, truth in a model, lambda beta-reduction (Unit 7)
- [ ] Cosine, TF-IDF, PMI/PPMI (Unit 8)
- [ ] Softmax loss, SGNS loss and gradient step, analogy by cosine (Unit 8)
- [ ] Naive Bayes, logistic regression update, perplexity (Unit 8)
- [ ] RNN gradient decay, scaled dot-product attention, BPE merges (Unit 8)
- [ ] Confusion matrix, accuracy, precision, recall, F1 (Units 8, 9, 10)
- [ ] BLEU clipped precision, MRR, Cohen's kappa (Units 9 and 10)
- [ ] Confidence interval, cost-sensitive evaluation, fairness metrics, WEAT, debiasing projection (Unit 10)

- [ ] Good-Turing adjusted counts (Unit 4)
- [ ] Earley parser trace (Unit 7)
- [ ] Sentiment scoring with negation and intensifiers (Unit 11)
- [ ] Frequency-based summarization and one TextRank iteration (Unit 11)
- [ ] IE evaluation: entity-level precision/recall/F1 (Unit 11)

---

## PART 4 — UNIT → PDF MAPPING

- [ ] Unit 1 — Introduction to NLP
  - Primary PDF: Introduction_to_NLP__2__pptx.pdf
  - Syllabus-only add-on: course logistics (no PDF)

- [ ] Unit 2 — Text Preprocessing
  - Primary PDF: Text_preprocessing_lctr_2_pptx.pdf

- [ ] Unit 3 — Morphological Analysis
  - Primary PDF: Morphological_Analysis_NLP.pdf

- [ ] Unit 4 — N-Grams, POS Tagging and Viterbi
  - Primary PDF: NLP_Day2_NGrams_POS_WordNet_pptx.pdf (slides 1 to 15)
  - Supporting PDF: 2_Distributional_Semantics_Embeddings_Classification_Sequence_Models.pdf (n-gram LM, add-one smoothing and perplexity numericals)
  - Syllabus-only add-on: Good-Turing smoothing (no PDF)

- [ ] Unit 5 — Conditional Random Fields (CRF)
  - Primary PDF: Conditional_Random_Fields__-__Repaired.pdf
  - Supporting PDF: NLP_Day2_NGrams_POS_WordNet_pptx.pdf (HMM and Viterbi background)
  - Syllabus-only add-on: Maximum Entropy models (no PDF)

- [ ] Unit 6 — WordNet and Its Variants
  - Primary PDF: WordNet_and_Variants_pptx.pdf
  - Supporting PDF: NLP_Day2_NGrams_POS_WordNet_pptx.pdf (slides 16 to 20: WordNet intro and graph centrality)
  - Syllabus-only add-on: semantic roles, SRL and ontologies (no PDF beyond a short mention in WordNet_and_Variants_pptx.pdf)

- [ ] Unit 7 — Parsing and Semantic Analysis
  - Primary PDF: 1_Parsing_and_Semantic_Analysis.pdf
  - Syllabus-only add-on: Earley parser (no PDF)

- [ ] Unit 8 — Distributional Semantics, Embeddings, Classification, Sequence Models
  - Primary PDF: 2_Distributional_Semantics_Embeddings_Classification_Sequence_Models.pdf
  - Syllabus-only add-on: SVM, neural network basics, GRU detail (no PDF)

- [ ] Unit 9 — Evaluation Metrics in NLP
  - Primary PDF: Evaluation_Matrices.pdf
  - Supporting PDF: 2_Distributional_Semantics_Embeddings_Classification_Sequence_Models.pdf (precision, recall, F1 and perplexity)
  - Supporting PDF: 1_Parsing_and_Semantic_Analysis.pdf (PARSEVAL)

- [ ] Unit 10 — NLP Applications and Ethical Considerations
  - Primary PDF: 3_NLP_Applications_and_Ethical_Considerations.pdf
  - Supporting PDF: Evaluation_Matrices.pdf (Cohen's Kappa, precision/recall/F1)

- [ ] Unit 11 — Syllabus-Only Applications (Sentiment, IE/NER, Summarization, Responsible NLP, Wrap-up)
  - No dedicated PDF; use textbook and the links you were given
  - Partial help from: WordNet_and_Variants_pptx.pdf (SentiWordNet, SenticNet)
  - Partial help from: Evaluation_Matrices.pdf (ROUGE)
  - Partial help from: 3_NLP_Applications_and_Ethical_Considerations.pdf (bias, privacy, responsible NLP checklist)
  - Partial help from: Conditional_Random_Fields__-__Repaired.pdf (NER with CRFs)
  - Partial help from: Text_preprocessing_lctr_2_pptx.pdf (negation caution in preprocessing)


---

## PART 5 — FINAL REVISION PASS

- [ ] Re-read all "Key Takeaways" slides (Introduction, Day 2, Text Preprocessing, WordNet, Unit 10 checklist)
- [ ] Revise all comparison tables (stemming vs lemmatization, BLEU vs ROUGE, edge-counting vs IC similarity, BERT vs T5 vs GPT)
- [ ] Revise all formulas on one page
- [ ] Re-solve every numerical in Part 3 without looking
- [ ] Finish Assignment 1 and Assignment 2 write-ups