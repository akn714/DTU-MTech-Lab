# WordNet and Its Variants – NLP

## 1. Lexical Resources in NLP

- **Lexical resource:** A structured collection of words, meanings and relationships used in Natural Language Processing.
- Provides information that raw text alone cannot easily provide, such as word senses, semantic relationships, sentiment and commonsense knowledge.
- Acts as a bridge between linguistic knowledge and statistical/neural NLP models.

### Categories

| Category | Examples | Purpose |
|---|---|---|
| Lexical-semantic networks | WordNet, IndoWordNet | Word meanings and relationships |
| Sentiment resources | SentiWordNet, SenticNet | Sentiment and emotion analysis |
| Knowledge graphs | ConceptNet, ATOMIC | Commonsense knowledge |
| Frame and role resources | FrameNet, PropBank, VerbNet | Semantic roles and events |

**Why they are useful:**
- Improve semantic understanding.
- Support multilingual and low-resource NLP.
- Provide interpretable knowledge for AI systems.
- Help evaluate semantic similarity and relatedness.

## 2. WordNet

- **WordNet:** A large lexical database of English that organizes words based on their meanings.
- Words are grouped into synonym sets called **synsets**.
- Each synset represents one particular meaning or concept.
- It connects concepts through semantic relationships.

### Synsets – Basic Unit of WordNet

A synset contains:
- Synonyms (lemmas).
- Gloss (short definition).
- Example sentence.
- Unique synset ID.

**Example:**

| Property | Value |
|---|---|
| Synset | car, auto, automobile |
| POS | Noun |
| Gloss | A motor vehicle with four wheels |
| Hypernym | Motor vehicle |
| Hyponyms | Sedan, convertible, hatchback |

**Important:** One word can belong to multiple synsets because it may have multiple meanings. This is called polysemy.

### WordNet Database Statistics

According to the lecture's WordNet 3.1 snapshot:

| Part of Speech | Synsets |
|---|---:|
| Noun | 82,115 |
| Verb | 13,767 |
| Adjective | 18,156 |
| Adverb | 3,621 |
| **Total** | **1,17,659** |

- Nouns dominate WordNet because of its taxonomic structure.
- WordNet provides a detailed inventory of word senses for WSD.

## 3. Semantic Relations in WordNet

| Relation | Meaning | Example |
|---|---|---|
| Hypernymy | General / IS-A relationship | Vehicle ← Car |
| Hyponymy | Specific / kind-of relationship | Car → Sedan |
| Meronymy | Whole-to-part relationship | Car → Engine |
| Holonymy | Part-to-whole relationship | Engine → Car |
| Antonymy | Opposite meaning | Hot ↔ Cold |
| Troponymy | A specific manner of performing an action | Whisper → Talk |
| Entailment | One action implies another | Snore → Sleep |

**Important:**
- Hypernym = broader concept.
- Hyponym = narrower concept.
- Meronym = part of something.
- Holonym = whole containing a part.

**POS organization:**
- Nouns and verbs mainly use hypernym/hyponym hierarchies.
- Adjectives and adverbs are organized around antonymy and related clusters.

## 4. WordNet as a Graph

WordNet can be represented as a graph:

$$
G = (V,E)
$$

Where:
- \(V\) = Vertices representing synsets/concepts.
- \(E\) = Edges representing semantic relationships.

### Example

'''text
             Vehicle
           /    |     \
         Car  Bicycle  Truck
         |
       Engine
'''

- Nodes represent concepts.
- Edges represent relationships.
- Hypernym/hyponym links form a directed hierarchy.
- Synonymy and antonymy links are symmetric.

### Important Graph Concepts

1. **Depth:** Distance of a node from the taxonomy root.
2. **Path Length:** Number of edges in the shortest path between two nodes.
3. **LCS (Lowest Common Subsumer):** Deepest common ancestor of two concepts.

**Why a graph and not just a tree?**
- A concept can have multiple hypernyms.
- Multiple types of relationships can connect concepts.
- The noun and verb hierarchies are approximately Directed Acyclic Graphs (DAGs).

**Applications:** Shortest-path algorithms, random walks, PageRank-style ranking and graph-based semantic similarity.

## 5. Semantic Similarity Using WordNet

- Semantic similarity measures how closely two words or concepts are related in meaning.
- WordNet uses its graph structure and information from corpora to calculate similarity.

### Three Main Approaches

| Approach | Working | Methods |
|---|---|---|
| Edge-counting | Uses graph path and depth | Path, WUP, LCH |
| Information Content (IC) | Uses corpus statistics and concept specificity | Resnik, Lin, Jiang-Conrath |
| Gloss / Feature-based | Compares definitions and word overlap | Lesk, Extended Lesk |

## 6. Edge-Counting Measures

These methods use WordNet's graph structure without requiring corpus statistics.

### A. Path Similarity

Measures similarity using the shortest path between two concepts.

**Formula:**

$$
Sim_{path}(c_1,c_2) =
\frac{1}{PathLen(c_1,c_2)+1}
$$

Where:
- \(PathLen\) = Number of edges in the shortest path.
- Higher similarity means a shorter path.

**Example:**

If the path length between two concepts is 2:

$$
Sim_{path} = \frac{1}{2+1}
= 0.333
$$

**Range:** \((0,1]\)

**Limitation:** Ignores hierarchy depth. Two edges near the root and two edges near the leaves receive the same score.

### B. Wu-Palmer Similarity (WUP)

- Measures similarity using the depth of the Lowest Common Subsumer (LCS).
- A deeper common ancestor indicates greater similarity.

**Formula:**

$$
Sim_{WUP}(c_1,c_2) =
\frac{2 \times Depth(LCS)}
{Depth(c_1)+Depth(c_2)}
$$

Where:
- \(LCS\) = Lowest Common Subsumer.
- \(Depth(c)\) = Depth of a concept from the taxonomy root.

**Example:**

Suppose:
- Depth of concept 1 = 5.
- Depth of concept 2 = 5.
- Depth of LCS = 3.

$$
Sim_{WUP} = \frac{2 \times 3}{5+5}
$$

$$
Sim_{WUP} = \frac{6}{10}=0.6
$$

**Range:** \((0,1]\)

**Advantage:** Considers hierarchy depth and generally provides more meaningful similarity than simple path counting.

### C. Leacock-Chodorow Similarity (LCH)

- Uses shortest path length and maximum taxonomy depth.
- Scales path length according to the size of the hierarchy.

**Formula:**

$$
Sim_{LCH}(c_1,c_2) =
-\log\left(
\frac{PathLen(c_1,c_2)}{2D}
\right)
$$

Where:
- \(D\) = Maximum depth of the taxonomy.
- \(PathLen\) = Shortest path between concepts.
- Natural logarithm is used in the lecture's example.

**Example:**

Given:
- \(D=3\)
- Path length = 2

$$
Sim_{LCH} =
-\ln\left(\frac{2}{2 \times 3}\right)
$$

$$
= -\ln(0.333)
\approx 1.099
$$

**Key point:** Higher score means greater similarity. Unlike Path and WUP, LCH is not restricted to the range 0 to 1.

## 7. Information Content (IC)-Based Measures

- Information Content measures how informative or specific a concept is.
- Rare concepts contain more information than common concepts.
- These methods use corpus statistics.

### Information Content Formula

$$
IC(c) = -\log P(c)
$$

Where:
- \(P(c)\) = Probability of encountering concept \(c\) or its descendants in a corpus.
- Lower probability means higher information content.

### A. Resnik Similarity

- Measures similarity using the information content of the LCS.
- A more specific common ancestor gives a higher score.

**Formula:**

$$
Sim_{Resnik}(c_1,c_2) =
IC(LCS(c_1,c_2))
$$

**Limitation:** Considers only the LCS information content, not the individual information content of both concepts.

### B. Lin Similarity

- Normalizes Resnik similarity using the information content of both concepts.
- Produces a score between 0 and 1.

**Formula:**

$$
Sim_{Lin}(c_1,c_2) =
\frac{2 \times IC(LCS)}
{IC(c_1)+IC(c_2)}
$$

**Advantage:** Provides a normalized similarity score and is widely used.

### C. Jiang-Conrath (JCN)

- Calculates semantic distance using information content.
- A smaller distance indicates more similar concepts.

**Distance Formula:**

$$
Dist_{JC}(c_1,c_2) =
IC(c_1)+IC(c_2)-2IC(LCS)
$$

The lecture also defines similarity as:

$$
Sim_{JC} = \frac{1}{Dist_{JC}}
$$

**Key point:** It is sensitive to corpus statistics. The reciprocal formula is undefined when the distance is zero.

### Numerical Example – Resnik, Lin and JCN

Given illustrative IC values:

| Concept | IC |
|---|---:|
| Dog | 6.90 |
| Cat | 7.10 |
| Animal (LCS) | 1.90 |

**1. Resnik:**

$$
Sim_{Resnik}=IC(Animal)=1.90
$$

**2. Lin:**

$$
Sim_{Lin} =
\frac{2 \times 1.90}{6.90+7.10}
$$

$$
= \frac{3.80}{14}=0.271
$$

**3. Jiang-Conrath:**

$$
Dist_{JC}=6.90+7.10-2(1.90)
$$

$$
Dist_{JC}=10.20
$$

$$
Sim_{JC}=\frac{1}{10.20}=0.098
$$

**Note:** These IC values are illustrative values from the lecture, used to demonstrate calculations.

## 8. Comparison of Semantic Similarity Measures

| Measure | Type | Needs Corpus? | Main Feature |
|---|---|---|---|
| Path | Edge-counting | No | Shortest path |
| WUP | Edge-counting | No | LCS depth |
| LCH | Edge-counting | No | Path scaled by taxonomy depth |
| Resnik | IC-based | Yes | IC of LCS |
| Lin | IC-based | Yes | Normalized IC similarity |
| JCN | IC-based | Yes | IC-based semantic distance |

**Remember:**
- Path, WUP and LCH use graph structure.
- Resnik, Lin and JCN use Information Content.
- Path is simple and fast.
- WUP considers hierarchy depth.
- Lin gives a normalized score.

## 9. Word Sense Disambiguation (WSD)

- **WSD:** The process of identifying the correct meaning of an ambiguous word based on its context.
- A word with multiple meanings is called a polysemous word.

**Example: Bank**

| Sense | Meaning |
|---|---|
| bank#n#1 | Financial institution |
| bank#n#2 | Land beside a river |
| bank#n#9 | A reserve or supply, e.g. blood bank |

WordNet provides candidate senses and their definitions (glosses) for WSD.

### Main WSD Approaches

1. **Knowledge-based:** Uses dictionaries and semantic relationships, e.g. Lesk algorithm.
2. **Supervised:** Trains classifiers using sense-labelled data such as SemCor.
3. **Unsupervised / Embedding-based:** Uses contextual embeddings such as BERT to identify the intended sense.

## 10. Lesk Algorithm

- A knowledge-based WSD algorithm.
- Compares the definition (gloss) of each candidate sense with the surrounding context.
- Selects the sense with the maximum word overlap.

### Simplified Lesk Algorithm

**Formula:**

$$
Score(s) =
|Words(Gloss(s)) \cap Words(Context)|
$$

**Selection:**

$$
BestSense = \arg\max_s Score(s)
$$

### Working

1. Identify the ambiguous word.
2. Retrieve its possible senses from WordNet.
3. Obtain the gloss of each candidate sense.
4. Compare each gloss with the context sentence.
5. Count overlapping words.
6. Select the sense with the highest overlap.

**Example:**

Sentence: "He deposited money in the bank."

- Candidate 1: Financial institution that accepts deposits.
- Candidate 2: Sloping land beside a river.
- Context contains words such as deposited and money.
- Financial institution has greater contextual overlap.

**Result:** Bank = Financial institution.

### Original vs Simplified Lesk

| Original Lesk | Simplified Lesk |
|---|---|
| Compares glosses of target and neighbouring words. | Compares candidate gloss directly with context. |
| Considers multiple neighbouring senses. | Uses direct word overlap. |
| Computationally expensive. | Faster and simpler. |

**Limitation:** Basic Lesk depends on word overlap, so it may struggle when definitions use different words with similar meanings.

## 11. Graph Centrality for WSD

- Uses WordNet as a graph.
- The most connected candidate sense in the context is considered more likely to be correct.

### Steps

1. Represent WordNet as a graph of synsets and semantic relations.
2. Find candidate senses for ambiguous words in the sentence.
3. Build a subgraph containing these candidate senses.
4. Calculate the centrality score of each candidate.
5. Select the sense with the highest centrality.

**Relevance:** Provides an unsupervised approach to WSD using graph connectivity.

## 12. Limitations of WordNet

- **Static database:** Cannot easily keep up with new words, slang and domain-specific terms.
- **English-centric:** Other languages have smaller or less mature WordNets.
- **Coarse/fine sense distinctions:** Some senses may be too detailed or too similar for practical tasks.
- **Limited named entities:** Sparse coverage of names and multi-word expressions.
- **No native sentiment:** Does not directly represent sentiment or emotions.
- **Limited relations:** Cannot represent arbitrary real-world facts like a general knowledge graph.

## 13. WordNet in Modern NLP

| Application | Use |
|---|---|
| Query Expansion | Adds synonyms and hypernyms to improve search results. |
| Knowledge-Enhanced LLMs | Adds semantic knowledge to language models. |
| Embedding Retrofitting | Uses WordNet relations to improve word embeddings. |
| Text Simplification | Replaces complex words with simpler synonyms. |
| Machine Translation | Supports cross-lingual word meaning. |
| Ontology Building | Builds concept hierarchies. |
| Question Answering | Helps identify the correct meaning of query terms. |
| Chatbots | Supports synonyms and intent normalization. |

## 14. Variants of WordNet and Related Resources

### A. SentiWordNet

- Built on top of WordNet.
- Assigns three sentiment scores to each synset:
  - Positive (Pos)
  - Negative (Neg)
  - Objective (Obj)

Each score lies between 0 and 1.

**Formula:**

$$
Pos(s)+Neg(s)+Obj(s)=1
$$

**Example:**

| Word | Positive | Negative | Objective |
|---|---:|---:|---:|
| Good | 0.750 | 0.000 | 0.250 |
| Bad | 0.000 | 0.625 | 0.375 |
| Excellent | 0.875 | 0.000 | 0.125 |

**Applications:** Sentiment analysis, opinion mining and review classification.

### B. Hindi WordNet / IndoWordNet

- Developed by CFILT, IIT Bombay.
- Hindi WordNet was created using the expansion approach, linking Hindi synsets with corresponding Princeton WordNet concepts.
- IndoWordNet extends this idea to 18+ Indian languages.
- Hindi acts as the pivot language.

**Applications:**
- Machine translation.
- Cross-lingual information retrieval.
- Regional-language NLP.

### C. SenticNet

- A concept-level resource focused on sentiment and affect.
- Contains concepts, polarity and four sentic dimensions.
- The lecture lists approximately 2,00,000 concepts.

**Applications:** Aspect-based sentiment analysis and emotion understanding.

### D. ConceptNet

- A large commonsense knowledge graph.
- Represents concepts and their relationships.
- Contains more than 30 relation types.
- The lecture lists approximately 8 million nodes and 21 million edges.

**Applications:** Commonsense reasoning, knowledge representation and embeddings.

## 15. Comparison of WordNet and Its Variants

| Resource | Main Focus | Structure | Application |
|---|---|---|---|
| WordNet | Word meanings | Synsets and semantic relations | Similarity, WSD |
| SentiWordNet | Sentiment polarity | Synsets with Pos/Neg/Obj scores | Sentiment analysis |
| Hindi WordNet / IndoWordNet | Multilingual semantics | Linked synsets | Regional-language NLP |
| SenticNet | Concept-level affect | Concepts and sentiment dimensions | Emotion analysis |
| ConceptNet | Commonsense knowledge | Multi-relational graph | Commonsense reasoning |

## 16. Other Important Lexical Resources

| Resource | Purpose |
|---|---|
| FrameNet | Organizes meaning using semantic frames and participant roles. Example: Buyer, Seller and Goods in a buying event. |
| PropBank | Assigns numbered semantic roles such as Arg0 and Arg1 to verbs. |
| VerbNet | Groups verbs by syntactic frames and semantic roles. |
| BabelNet | Multilingual encyclopedic dictionary combining WordNet, Wikipedia and Wiktionary. |
| EuroWordNet | Connects WordNets of European languages through a shared Inter-Lingual Index. |
| ATOMIC | Commonsense knowledge graph focused on everyday causal and social reasoning. |

## 17. Key Takeaways

- WordNet organizes word meanings using synsets and semantic relationships.
- Its graph structure enables semantic similarity and WSD.
- Edge-counting methods use graph structure only.
- IC-based methods use corpus statistics to measure concept specificity.
- Lesk uses gloss overlap for WSD.
- Graph centrality uses connectivity to identify likely word senses.
- WordNet variants extend lexical knowledge to sentiment, multilinguality, affect and commonsense reasoning.
- These resources remain useful for grounding, interpretability and low-resource NLP.

---

## Important Topics for Revision

- Lexical Resources in NLP and their categories.
- WordNet definition, synsets, gloss and database statistics.
- Semantic relations: Hypernymy, Hyponymy, Meronymy, Holonymy, Antonymy, Troponymy and Entailment.
- WordNet as a Graph: vertices, edges, DAG, depth, path length and LCS.
- Semantic Similarity and its three approaches.
- Path Similarity formula and numerical example.
- Wu-Palmer Similarity formula and numerical example.
- Leacock-Chodorow Similarity formula and numerical example.
- Information Content formula.
- Resnik, Lin and Jiang-Conrath formulas and numerical example.
- Comparison of all six similarity measures.
- Word Sense Disambiguation (WSD) and its approaches.
- Lesk Algorithm: formula, steps and example.
- Original Lesk vs Simplified Lesk.
- Graph Centrality for WSD.
- Limitations and modern applications of WordNet.
- SentiWordNet and its three sentiment scores.
- Hindi WordNet / IndoWordNet.
- SenticNet and ConceptNet.
- Comparison of WordNet variants.
- FrameNet, PropBank, VerbNet, BabelNet, EuroWordNet and ATOMIC.