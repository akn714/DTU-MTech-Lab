# AIML End-Sem Checklist

## Exam rules (read once)
- [ ] Attempt exactly the required number of questions; cross out any extra one you don't want graded
- [ ] Attempt all sub-parts of a question together, in one place
- [ ] Keep answers point-to-point (no long bookish paragraphs); show intermediate steps for step-marking
- [ ] Never leave a required question blank
- [ ] Numerical-heavy: Decision Trees, Neural Nets, Backprop, Game Tree / Minimax / Alpha-Beta, Regression, Logistic Regression loss
- [ ] Theory / differentiation / Why-What-How only: Unit 4 (after Alpha-Beta) and Unit 5 (RL), with no RL numericals
- [ ] Midsem syllabus (Unit 1 and 2) must be covered fully
- Refer: Doubt-session doc https://docs.google.com/document/d/1AlyMcwTJU1Ss4HNKcS1gXjx_vkdKZKiZkJ4XF6TTe9s/edit?tab=t.0

---

## UNIT 1: Intro to AI, Agents, Search
**Refer (unit):** AIML_Notes1.pdf, AIML_Notes2.pdf, AI_Lec11-notes.pdf, AI_Lec12-notes.pdf

### 1.1 Introduction to AI
**Refer:** AIML_Notes1.pdf (first slides: What is AI, applications, problems in AI, AI techniques)
- [ ] Definition of AI (McCarthy, Simon, Elaine Rich)
- [ ] Scope of AI, history and milestones
- [ ] Applications: robotics, NLP, vision, speech recognition, expert systems
- [ ] What AI can / can't do; challenges in AI
- [ ] Ethics and impact of AI
- [ ] AI techniques: search, knowledge, abstraction
- [ ] Problem-solving techniques: search, reasoning, learning, decision-making
- Note: history, milestones and ethics are not detailed in the PDFs, so use the syllabus and a textbook

### 1.2 Intelligent Agents
**Refer:** AIML_Notes1.pdf (agent slides, handwritten Lec-4 to Lec-6 pages, PEAS / PAGE slides)
- [ ] Definition of an agent; sensors, actuators, percepts, percept sequence, actions
- [ ] Agent function vs agent program
- [ ] Types of agents: human, robotic, software
- [ ] Agent architectures: simple reflex, model-based reflex, goal-based, utility-based, learning agents
- [ ] Disadvantages of table-driven / reflex agents
- [ ] PEAS and PAGE descriptions (StudentBot, Automatic Taxi Driver, vacuum cleaner)
- [ ] Performance measures

### 1.3 Environments
**Refer:** AIML_Notes1.pdf (handwritten pages on environment types and complexity)
- [ ] Fully vs partially observable
- [ ] Deterministic vs stochastic vs strategic
- [ ] Episodic vs sequential
- [ ] Static vs dynamic
- [ ] Discrete vs continuous
- [ ] Single-agent vs multi-agent
- [ ] Knowledge risk and input risk (complexity of agent environment)

### 1.4 Rationality
**Refer:** AIML_Notes1.pdf (Rational Agents, Autonomous Agent slides, handwritten rationality and summary pages)
- [ ] Definition of rationality, rational action
- [ ] Perfect rationality vs bounded rationality
- [ ] Human vs machine rationality
- [ ] Autonomy and adaptability
- [ ] Optimality vs bounded rationality
- [ ] Resource and knowledge limitations

### 1.5 State Space Search
**Refer:** AIML_Notes2.pdf (pages 1-15)
- [ ] State, initial state, action/operator, plan, goal, path cost
- [ ] Problem formulation, search problem (S, S0, A, G)
- [ ] Searching process and general search algorithm (fringe, select, merge)
- [ ] Problem formulations: 8-Queens (3 formulations), 8-Puzzle, Water Jug (state, initial, goal, 11 operators)
- [ ] Explicit vs implicit search space
- [ ] Search tree vs search graph: root, ancestor, descendant, leaf, branching factor, complete/partial path
- [ ] Search strategy properties: completeness, optimality, time and space complexity

### 1.6 Uninformed Search
**Refer:** AIML_Notes2.pdf (pages 16-27: BFS, DFS, DLS, DFID, BFS vs DFS) and AI_Lec11-notes.pdf (page 1: Uniform Cost Search, list of uninformed searches)
- [ ] BFS: algorithm, FIFO queue, complete, optimal (if equal step cost), time and space O(b^d), the 35-years / 111 TB example
- [ ] DFS: algorithm, LIFO stack, not complete (infinite depth), not optimal, time O(b^m), space O(b*m)
- [ ] Depth-Limited Search (cutoff)
- [ ] Iterative Deepening DFS (DFID): complete, optimal, linear space
- [ ] Uniform Cost Search: cheapest first, g(n), O(b^(C*/e)), complete and optimal
- [ ] Bidirectional search (overview only; just listed in AI_Lec11-notes.pdf)
- [ ] BFS vs DFS comparison table

### 1.7 Informed Search
**Refer:** AI_Lec11-notes.pdf (pages 3-6: heuristics, best-first intro) and AI_Lec12-notes.pdf (tree/graph search, Greedy, A*)
- [ ] Heuristics: h(n), SLD, misplaced tiles, tile distance
- [ ] Best-First Search: f(n), priority queue, tree-search vs graph-search (explored set / duplicate checking)
- [ ] BFS and UCS as special cases of best-first (f=depth, f=g)
- [ ] Greedy Best-First: f(n)=h(n), not complete, not optimal, O(b^m), the Romania map trace and the Iasi-Neamt loop
- [ ] A*: f(n)=g(n)+h(n), Romania trace to Bucharest (cost 418)
- [ ] Admissible and consistent heuristics, A* optimality

---

## UNIT 2: Machine Learning Basics, Evaluation
**Refer (unit):** Evaluation_of_ML_Models_I.pdf, 4__Regression.pdf, NN_Set1.pdf, Backpropagation_notes.pdf, plus the syllabus for topics no PDF covers

### 2.1 Types of ML
**Refer:** 4__Regression.pdf (pages 2-5: regression, notation, supervised learning paradigm); syllabus for the rest
- [ ] Supervised, unsupervised, reinforcement learning
- [ ] Labeled data, training vs testing data, applications
- [ ] Classification vs regression (discrete vs continuous target)
- [ ] Notation: x(i), y(i), training example, training set, X and Y spaces

### 2.2 Data Preprocessing
**Refer:** Syllabus only for feature selection, Min-Max scaling and imputation (no PDF covers them). Z-score style normalization: Backpropagation_notes.pdf (page 4, "Normalization")
- [ ] Feature selection: filter, wrapper, embedded
- [ ] Scaling: Min-Max, Z-score standardization
- [ ] Missing data: mean, median, KNN imputation
- [ ] Curse of dimensionality
- [ ] Curve fitting, polynomial regression and its limitations

### 2.3 Loss Functions
**Refer:** NN_Set1.pdf (pages 7-8: hinge and cross-entropy), 4__Regression.pdf (page 8: least squares), Logistic_Regression_as_NN.pdf (cross-entropy loss), 3__Decision_Trees.pdf (misclassification loss)
- [ ] MSE / least squares
- [ ] Cross-entropy (binary and categorical)
- [ ] Hinge loss (binary and multiclass)
- [ ] Misclassification loss (decision trees)

### 2.4 Model Evaluation
**Refer:** Evaluation_of_ML_Models_I.pdf (whole file)
- [ ] Why evaluation is necessary
- [ ] Bias vs variance, underfitting vs overfitting, trade-off
- [ ] Train / validation / test split, size of test set
- [ ] Model selection
- [ ] K-fold cross-validation, Leave-One-Out CV (LOOCV)
- [ ] Validation curves, learning curves (high bias vs high variance)
- [ ] Confusion matrix (binary and multi-class)
- [ ] Accuracy, Precision, Recall, Specificity
- [ ] Accuracy vs Precision vs Recall (when to use which)
- [ ] Precision-Recall trade-off, PR curve, AUC of PR curve
- [ ] F1 score
- [ ] ROC curve and AUC (not covered in the PDF, so use the syllabus and a textbook)

---

## UNIT 3: Regression, Decision Trees, Neural Networks
**Refer (unit):** 4__Regression.pdf, Logistic_Regression_as_NN.pdf, 3__Decision_Trees.pdf, NN_Set1.pdf, NN_Set2.pdf, Backpropagation_notes.pdf

### 3.1 Linear Regression
**Refer:** 4__Regression.pdf; end-sem notes (Batch GD vs SGD table)
- [ ] Hypothesis h(x)=theta^T x, intercept term x0=1
- [ ] Simple, multiple regression; line, plane, hyperplane
- [ ] Cost function J(theta), least squares, convexity
- [ ] Gradient of J and the LMS / Widrow-Hoff update rule
- [ ] Batch GD vs Stochastic GD vs Mini-batch GD (pros, cons, table)
- [ ] Learning rate alpha
- [ ] Error decomposition: SST = SSE + SSM (proof; done on board in class, so write it from your own class notes)
- [ ] Normal equation and least squares revisited (derivation; same, the PDF only has the title slide)

### 3.2 Logistic Regression
**Refer:** Logistic_Regression_as_NN.pdf (pages 1-3)
- [ ] Role in classification, comparison with linear regression
- [ ] Sigmoid / logistic function, logits
- [ ] y_hat = sigmoid(wx+b), number of parameters (12289 example)
- [ ] Binary cross-entropy cost function
- [ ] Gradient descent for logistic regression (w, b update)
- [ ] Multi-class: softmax, cross-entropy loss (Goal 3), parameters 12289x3
- [ ] Practice: basic loss/cost calculation from sample data and weights

### 3.3 Decision Trees
**Refer:** 3__Decision_Trees.pdf (whole file)
- [ ] Structure, if-then rules, interpretability
- [ ] When to use decision trees
- [ ] ID3 vs C4.5 vs CART
- [ ] Greedy, top-down, recursive partitioning
- [ ] Entropy, Information Gain, Gini impurity, misclassification loss (Gini is in the syllabus; check the PDF slides and a textbook)
- [ ] PlayTennis worked example (numerical)
- [ ] Hypothesis space search and inductive bias (ID3 vs Candidate-Elimination)
- [ ] Overfitting and avoiding it: early stopping, pruning
- [ ] Reduced-error pruning, rule post-pruning (and why convert tree to rules)
- [ ] Continuous-valued attributes (thresholds)
- [ ] Gain ratio and its issues
- [ ] Missing attribute values
- [ ] Advantages, limitations, use cases

### 3.4 Neural Networks
**Refer:** NN_Set1.pdf (whole file); Logistic_Regression_as_NN.pdf (pages 3-5 for NN intro and layers)
- [ ] Biological motivation, ALVINN, appropriate problems for ANN
- [ ] Perceptron: AND, OR, bias, sign output
- [ ] Linear separability, XOR failure, m-of-n functions
- [ ] Perceptron training rule
- [ ] Gradient descent / delta rule (derivation of dE/dw)
- [ ] MLP architecture, feedforward, hidden layers
- [ ] Matrix shapes (w1, b1, w2, b2)
- [ ] Activation functions and derivatives: sigmoid, tanh, hard tanh, ReLU
- [ ] Loss functions: hinge, binary and categorical cross-entropy

### 3.5 Forward Pass and Backpropagation
**Refer:** NN_Set2.pdf (numerical forward/backward pass), Backpropagation_notes.pdf (derivations, activations, initialization, optimization), Logistic_Regression_as_NN.pdf (pages 4-5: propagation equations, shapes)
- [ ] Forward propagation worked example (Net, out, 2 outputs)
- [ ] Error calculation (E total)
- [ ] Backward pass by chain rule; w41 update numerical
- [ ] Vectorised forward propagation (shapes, broadcasting, batch of m examples)
- [ ] Backprop derivations for dL/dw3, dL/dw2 (cache of forward values)
- [ ] Vanishing and exploding gradients
- [ ] Why activation functions are needed (linear collapse)
- [ ] Input normalization (use same mean and sigma on the test set)
- [ ] Weight initialization: Xavier, He
- [ ] Mini-batch GD, momentum
- [ ] Practice: forward pass with ReLU, loss, dL/dw, dL/dv, w = w - alpha * dL/dw

---

## UNIT 4: Games, Uncertainty, MDPs
**Refer (unit):** No class PDF for this unit. Use the syllabus plus the links below
- Bellman Equation: https://www.geeksforgeeks.org/machine-learning/bellman-equation/?utm_source=perplexity
- Bellman Equation and Value Iteration: https://shivang-ahd.medium.com/bellman-equation-and-value-iteration-in-dynamic-programming-609219f5d3e1
- MDP (MIT): https://introml.mit.edu/notes/mdp.html?utm_source=perplexity
- MDP (UQ): https://uq.pressbooks.pub/mastering-reinforcement-learning/chapter/markov-decision-processes/

### 4.1 Game Playing (numericals)
**Refer:** No PDF or link provided; use your class notes / textbook (game tree, Minimax, Alpha-Beta are marked important numericals)
- [ ] Two-player zero-sum games, game tree representation
- [ ] Minimax algorithm (solve on a tree)
- [ ] Alpha-Beta pruning (solve on a tree), pruning efficiency
- [ ] Complex game strategies

### 4.2 Stochastic Decisions (theory only from here)
**Refer:** No PDF or link provided; use your class notes / textbook
- [ ] Expectimax, stochastic games
- [ ] Decision-making under uncertainty
- [ ] Markov chains, state transitions
- [ ] Hidden Markov Models (HMMs)

### 4.3 Markov Decision Processes
**Refer:**
- MIT MDP notes: https://introml.mit.edu/notes/mdp.html?utm_source=perplexity
- UQ MDP chapter: https://uq.pressbooks.pub/mastering-reinforcement-learning/chapter/markov-decision-processes/
- Bellman (GeeksforGeeks): https://www.geeksforgeeks.org/machine-learning/bellman-equation/?utm_source=perplexity
- Bellman and Value Iteration (Medium): https://shivang-ahd.medium.com/bellman-equation-and-value-iteration-in-dynamic-programming-609219f5d3e1
- [ ] States, actions, transition model, rewards
- [ ] Policies, V(s), Q(s,a)
- [ ] Bellman equations, V* and Q*, optimal policy
- [ ] Policy evaluation, policy iteration, value iteration, convergence
- [ ] Applications: robot navigation, resource allocation

---

## UNIT 5: Reinforcement Learning (theory only, no numericals)
**Refer (unit):** No class PDF. Use the syllabus plus these links
- Bellman and Value Iteration: https://shivang-ahd.medium.com/bellman-equation-and-value-iteration-in-dynamic-programming-609219f5d3e1
- MDP (UQ, RL-focused): https://uq.pressbooks.pub/mastering-reinforcement-learning/chapter/markov-decision-processes/
- Q-Learning, TD, SARSA, Actor-Critic: no source provided, so use your class notes / textbook
- [ ] Intro to RL, exploration vs exploitation
- [ ] Discount factor: immediate vs long-term reward
- [ ] Policy iteration and value iteration (Bellman optimality)
- [ ] Temporal Difference learning, TD(0) vs Monte Carlo advantages
- [ ] Q-Learning
- [ ] SARSA (on-policy) and Q-Learning vs SARSA difference
- [ ] Actor-Critic: architecture and advantages
- [ ] Prepare Why / What / How and differentiation questions

---

## PDF STUDY ORDER (exact file names)
1. [x] AIML_Notes1.pdf  (Unit 1.1 to 1.4)
2. [x] AIML_Notes2.pdf  (Unit 1.5 to 1.6)
3. [x] AI_Lec11-notes.pdf  (Unit 1.6 UCS, 1.7 heuristics)
4. [x] AI_Lec12-notes.pdf  (Unit 1.7 Greedy, A*)
5. [x] Evaluation_of_ML_Models_I.pdf  (Unit 2.4)
6. [x] 4__Regression.pdf  (Unit 2.1, 3.1)
7. [x] Logistic_Regression_as_NN.pdf  (Unit 3.2)
8. [x] 3__Decision_Trees.pdf  (Unit 3.3)
9. [x] NN_Set1.pdf  (Unit 3.4, 2.3)
10. [x] NN_Set2.pdf  (Unit 3.5)
11. [x] Backpropagation_notes.pdf  (Unit 3.5)
12. [x] Unit 4 links: Bellman Equation, then Markov Decision Process
13. [ ] Unit 5 (RL): syllabus plus class notes / textbook
14. [ ] Final revision: past numericals (NN, Decision Tree, Minimax, Alpha-Beta) and the doubt-session doc