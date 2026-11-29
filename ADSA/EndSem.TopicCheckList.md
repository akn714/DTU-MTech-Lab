# ADSA End-Sem Preparation Checklist

## PART A: PDF Study Order (15 PDFs, in this sequence)

- [x] 1. `Unit_1_Basics_algorithm.pdf` (foundation for everything else)
- [ ] 2. `master_theorem.pdf` (practice for solving recurrences)
- [ ] 3. `Unit_2_divide-and-conquer_Approach.pdf`
- [ ] 4. `Binary_and_binomial_heaps.pdf`
- [ ] 5. `2_Linear_Time_Sorting.pdf`
- [ ] 6. `6_Red_Black_Tree.pdf`
- [ ] 7. `Graph_ALgo_BFS_DFS.pdf`
- [ ] 8. `Cut_vertices__Cut_Edges.pdf` (needs DFS from the previous PDF)
- [ ] 9. `Greedy_algorithms.pdf`
- [ ] 10. `MST2.pdf` (needs greedy and heaps)
- [ ] 11. `Shortest_path_complete.pdf` (Dijkstra uses greedy and a priority queue)
- [ ] 12. `DP_PPT.pdf` (DP intro, Matrix Chain, LCS, Floyd-Warshall)
- [ ] 13. `DP_Rod_cutting_final.pdf`
- [ ] 14. `0_1_Knapsack_final.pdf`
- [ ] 15. `Backtracking_final.pdf`

---

## PART B: Topic Checklist (follows the PDF order above)

### 1. Basics of Algorithms (`Unit_1_Basics_algorithm.pdf`)
- [ ] What an algorithm is: correctness, termination, input/output, performance
- [ ] Design vs analysis of algorithms
- [ ] Time complexity and space complexity
- [ ] Factors affecting running time
- [ ] RAM computer model
- [ ] Machine-independent (asymptotic) analysis
- [ ] Worst-case, average-case, best-case analysis
- [ ] Asymptotic notations: Big-O, Theta, Omega (definitions and comparisons)
- [ ] Order of growth: O(1) < O(log log n) < O(log n) < O(n) < O(n log n) < O(n^2) < O(n^3) < O(2^n) < O(n!) < O(n^n)
- [ ] Time complexity of non-recursive algorithms (frequency count method)
- [ ] Nested loops, loops with n/2, n/3 and logarithmic steps
- [ ] Practice MCQs: loop complexity, ordering functions, true/false asymptotic claims
- [ ] Forming recurrence relations (factorial, binary search, g(n) and f(n) examples)
- [ ] Fibonacci recurrence
- [ ] Solving recurrences: Iteration (unrolling) method
- [ ] Summation formulas: arithmetic, geometric, harmonic
- [ ] Solving recurrences: Recursion-tree method (example T(n) = T(n/4) + T(n/2) + n^2)
- [ ] Solving recurrences: Substitution method
- [ ] Solving recurrences: Master method

### 2. Master Theorem (`master_theorem.pdf`)
- [ ] Form T(n) = aT(n/b) + f(n), with a >= 1 and b > 1
- [ ] Case 1: f(n) = O(n^(log_b a - e))
- [ ] Case 2: f(n) = Theta(n^(log_b a) * log^k n)
- [ ] Case 3: f(n) = Omega(n^(log_b a + e)) plus the regularity condition
- [ ] When the Master Theorem does NOT apply: a not constant, a < 1, f(n) negative, non-polynomial gap (e.g. n/log n), regularity condition violated
- [ ] Solve all 22 practice problems, then check against the solutions

### 3. Divide and Conquer (`Unit_2_divide-and-conquer_Approach.pdf`)
- [ ] Divide, conquer and combine paradigm
- [ ] Merge sort: algorithm, merge procedure, example, complexity
- [ ] Quick sort: algorithm, partition procedure, pivot selection strategies, complexity
- [ ] Integer multiplication: T(n) = 4T(n/2) + O(n), then the improved 3-multiplication (Karatsuba) version
- [ ] Complex number multiplication trick
- [ ] Matrix multiplication: naive O(n^3)
- [ ] Strassen's matrix multiplication (7 subproblems)
- [ ] Binary heap basics: complete binary tree, max-heap and min-heap
- [ ] Heapify, insert into max-heap, delete-max (pseudocode and complexity)

### 4. Heaps (`Binary_and_binomial_heaps.pdf`)
- [ ] Priority queue operations and applications (Dijkstra, Prim, Huffman, heapsort)
- [ ] Binary heap definition, properties, height = log N
- [ ] Array implementation: parent, left and right index formulas
- [ ] Insert (bubble up), decrease-key, delete-min (bubble down)
- [ ] Heapsort
- [ ] Union of binary heaps is not efficient (Theta(N))
- [ ] Binomial tree: recursive definition, properties (2^k nodes, height k, root degree k, binomial coefficient at each depth)
- [ ] Binomial heap: definition and properties, relation to binary representation of N, at most log N + 1 trees
- [ ] Binomial heap implementation (key, degree, parent, child, sibling)
- [ ] Binomial heap operations: Union, Delete-min, Decrease-key, Delete, Insert
- [ ] Amortized analysis of N inserts = O(N)
- [ ] Comparison table: Linked list vs Binary vs Binomial vs Fibonacci vs Relaxed heaps

### 5. Linear-Time Sorting (`2_Linear_Time_Sorting.pdf`)
- [ ] Review: insertion, merge, heap and quick sort (cases and in-place or not)
- [ ] Counting sort: algorithm, working, O(n + k), stability, limitations
- [ ] Radix sort: LSD-first idea, uses a stable sort, O(d(n + k)), floating-point discussion
- [ ] Bucket sort: steps, uniform distribution assumption, expected O(n), worst case

### 6. Red-Black Trees (`6_Red_Black_Tree.pdf`)
- [ ] BST review: property, inorder, preorder and postorder walks
- [ ] BST search (recursive and iterative), insert, minimum, successor, predecessor, delete (3 cases)
- [ ] Sorting with BSTs and its running time
- [ ] The 5 red-black properties
- [ ] Black-height
- [ ] Proof that height h <= 2 lg(n + 1)
- [ ] O(lg n) time for search, min, max, successor, predecessor
- [ ] Insert and Delete need special care (rotations and recolouring)

### 7. Graph Traversal (`Graph_ALgo_BFS_DFS.pdf`)
- [ ] Graph representation: adjacency matrix vs adjacency list, trade-offs
- [ ] BFS: algorithm, step-by-step example, visited table, O(n + m) complexity
- [ ] DFS: algorithm, example, path tracking, colours (white/gray/black), discovery and finish times, complexity
- [ ] DFS edge classification: tree, back, forward, cross
- [ ] Back edge means a cycle in a directed graph

### 8. Cut Vertices, Bridges, Biconnected Components (`Cut_vertices__Cut_Edges.pdf`)
- [ ] Definitions: articulation point, bridge, biconnected component
- [ ] Brute-force approach for articulation points and its complexity
- [ ] DFS-based articulation points (root with 2+ children, non-root rule with back edges, leaves are never articulation points)
- [ ] Finding bridges using LOW values: (u,v) is a bridge if LOW(v) > u.d
- [ ] Biconnected components algorithm
- [ ] Time complexity analysis
- [ ] Connected components and topological ordering (listed in the syllabus, so revise from this PDF and your class notes)

### 9. Greedy Algorithms (`Greedy_algorithms.pdf`)
- [ ] Greedy method and optimisation problems
- [ ] Fractional knapsack: ratio Pi/Wi, sorting, worked example
- [ ] Job sequencing with deadlines: steps, Gantt chart, worked example
- [ ] Activity selection problem and the greedy algorithm
- [ ] Huffman coding: building the tree, assigning codes, encoding and decoding

### 10. Minimum Spanning Trees (`MST2.pdf`)
- [ ] Spanning tree and MST definitions, MST not unique
- [ ] Cycle property and cut property (with proofs)
- [ ] Generic MST algorithm, safe edges, light edge
- [ ] Safe-edge theorem and its corollary
- [ ] Kruskal's algorithm with disjoint sets, O(E log V)
- [ ] Prim's algorithm, O(E log V) with a binary heap, O(E + V log V) with a Fibonacci heap

### 11. Shortest Paths (`Shortest_path_complete.pdf`)
- [ ] Single-source shortest path problem
- [ ] Optimal substructure, triangle inequality, negative-weight cycles
- [ ] Initialize-single-source and relaxation
- [ ] Bellman-Ford: algorithm, negative-cycle detection, O(VE)
- [ ] DAG shortest paths using topological sort (one pass)
- [ ] Dijkstra's algorithm with a priority queue, running time, no negative edges

### 12. Dynamic Programming Basics (`DP_PPT.pdf`)
- [ ] What DP is, and how it differs from divide and conquer
- [ ] Fibonacci: recursive vs bottom-up
- [ ] Elements of DP: simple subproblems, optimal substructure, overlapping subproblems
- [ ] Top-down (memoization) vs bottom-up
- [ ] Matrix Chain Multiplication: parenthesization, recurrence m[i,j], worked example, O(n^3) time and O(n^2) space
- [ ] Longest Common Subsequence: definition, recurrence C[i,j], table filling, recovering the LCS
- [ ] All-pairs shortest paths and the Floyd-Warshall algorithm

### 13. Rod Cutting (`DP_Rod_cutting_final.pdf`)
- [ ] Problem statement and 2^(n-1) ways to cut
- [ ] Optimal substructure: r_n = max(p_i + r_(n-i))
- [ ] Recursive top-down solution and why it is exponential (2^n calls)
- [ ] Bottom-up solution in O(n^2)
- [ ] Extended version that outputs the actual cuts (array s)

### 14. 0/1 Knapsack (`0_1_Knapsack_final.pdf`)
- [ ] Problem definition and the difference from fractional knapsack
- [ ] Why the first attempt B[k] fails (no subproblem optimality)
- [ ] Recurrence B[k,w] (two cases)
- [ ] Algorithm with 1D arrays, O(nW), pseudo-polynomial time
- [ ] Worked example (n = 4, M = 8, answer 29) with table and backtracking to find the chosen items

### 15. Backtracking (`Backtracking_final.pdf`)
- [ ] Backtracking idea: DFS with pruning, state space tree
- [ ] Promising vs non-promising nodes, pruned state space tree
- [ ] General backtracking algorithm (checknode)
- [ ] Sum of subsets: state space tree, promising function, sumOfSubsets algorithm
- [ ] n-Queens problem (4-queens and 8-queens), placement check function
- [ ] Hamiltonian circuits problem and algorithm

---

## PART C: Final Revision
- [ ] Revise all recurrences and complexities in one table (sorting, heaps, graphs, MST, shortest paths, DP)
- [ ] Redo the Master Theorem problems and the loop-complexity MCQs
- [ ] Solve one worked problem per algorithm by hand
- [ ] Compare Greedy vs DP vs Backtracking vs Divide and Conquer
