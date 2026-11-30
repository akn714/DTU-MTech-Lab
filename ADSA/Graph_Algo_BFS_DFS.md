# Graph Traversal Techniques: BFS and DFS

## 1. Graph Representation

A graph consists of **vertices (V)** and **edges (E)**. Two common ways to represent a graph are:

### A. Adjacency Matrix
- Uses a 2D array of size n × n, where n is the number of vertices.
- A[i][j] = 1 if an edge exists between vertices i and j; otherwise 0.
- Space Complexity: **O(n²)**.
- Checking whether an edge exists: **O(1)**.
- Suitable for **dense graphs** (graphs with many edges).

### B. Adjacency List
- Uses an array of linked lists.
- Each list stores the vertices adjacent to a particular vertex.
- Space Complexity: **O(n + m)**, where n = vertices and m = edges.
- Checking whether an edge exists takes more time than in a matrix.
- Suitable for **sparse graphs** (graphs with fewer edges).

### Adjacency Matrix vs Adjacency List

| Adjacency Matrix | Adjacency List |
|---|---|
| Uses O(n²) space | Uses O(n + m) space |
| Edge checking: O(1) | Edge checking: O(degree of vertex) |
| Suitable for dense graphs | Suitable for sparse graphs |
| Uses a 2D array | Uses an array of lists |

**Important:** Sum of degrees of all vertices in an undirected graph:

Σ deg(v) = 2m

---

## 2. Generic Graph Search

Generic Graph Search is a general method to visit all reachable vertices of a graph.

**Basic steps:**
1. Mark all vertices as unvisited.
2. Select an unvisited vertex as the starting vertex.
3. Mark it as visited.
4. Visit an unvisited neighbour.
5. Continue until no unvisited neighbours remain.
6. Repeat for any remaining unvisited vertices.

**Important variables:**
- Mark[]: Stores whether a vertex is visited.
- P[]: Stores the parent of each vertex.
- Num[]: Stores the visiting order.
- Com[]: Stores the connected component number.

BFS and DFS are implementations of Generic Graph Search.

---

## 3. Breadth-First Search (BFS)

**Definition:** BFS is a graph traversal algorithm that visits vertices level by level, exploring all immediate neighbours before moving to the next level.

**Data Structure Used:** Queue (FIFO - First In, First Out).

### Working
1. Mark all vertices as unvisited.
2. Mark the source vertex as visited and insert it into the queue.
3. Remove a vertex from the front of the queue.
4. Visit all its unvisited neighbours and insert them into the queue.
5. Repeat until the queue becomes empty.

### BFS Diagram

        Source (A)
        /       \\\\
       B         C
      / \\\\       / \\\\
     D   E     F   G

BFS Traversal: A → B → C → D → E → F → G

### Pseudocode

    BFS(G, source):
        Mark all vertices unvisited
        Create an empty queue Q
        Mark source as visited
        Enqueue(Q, source)

        while Q is not empty:
            v = Dequeue(Q)

            for each neighbour w of v:
                if w is unvisited:
                    Mark w as visited
                    Enqueue(Q, w)

### Why does BFS use a Queue?
A queue follows FIFO order, ensuring that vertices discovered first are explored first. This helps BFS visit vertices level by level.

### Applications of BFS
- Finding the shortest path in an unweighted graph.
- Finding connected components.
- Checking graph connectivity.
- Level-order traversal of trees.

### Time Complexity
| Representation | Time Complexity |
|---|---|
| Adjacency List | O(V + E) |
| Adjacency Matrix | O(V²) |

Space Complexity: **O(V)** for the visited table and queue.

**Important:** BFS finds the shortest path in terms of number of edges in an unweighted graph.

---

## 4. BFS Example from the PDF

The PDF uses vertex **2** as the source.

Adjacency lists are explored in the order shown in the PDF.

**Traversal order:**

2 → 8 → 1 → 4 → 0 → 9 → 3 → 7 → 5 → 6

**Queue working:**

| Step | Removed | Newly Added | Queue |
|---|---|---|---|
| 1 | 2 | 8, 1, 4 | 8, 1, 4 |
| 2 | 8 | 0, 9 | 1, 4, 0, 9 |
| 3 | 1 | 3, 7 | 4, 0, 9, 3, 7 |
| 4 | 4 | None | 0, 9, 3, 7 |
| 5 | 0 | None | 9, 3, 7 |
| 6 | 9 | None | 3, 7 |
| 7 | 3 | 5 | 7, 5 |
| 8 | 7 | 6 | 5, 6 |
| 9 | 5 | None | 6 |
| 10 | 6 | None | Empty |

When the queue becomes empty, BFS stops.

---

## 5. Depth-First Search (DFS)

**Definition:** DFS is a graph traversal algorithm that explores as deeply as possible along one path before backtracking.

**Data Structure Used:** Stack (LIFO - Last In, First Out) or recursion.

### Working
1. Mark all vertices as unvisited.
2. Start from a source vertex and mark it visited.
3. Visit an unvisited neighbour recursively.
4. Continue deeper until no unvisited neighbour exists.
5. Backtrack to the previous vertex.
6. Repeat until all reachable vertices are visited.

### DFS Diagram

        Source (A)
        /       \\\\
       B         C
      / \\\\
     D   E

One possible DFS Traversal: A → B → D → E → C

*The exact traversal depends on the order in which neighbours are considered.*

### Recursive Pseudocode

    DFS(v):
        Mark v as visited

        for each neighbour w of v:
            if w is unvisited:
                DFS(w)

### Why does DFS use a Stack?
A stack follows LIFO order. It helps DFS continue exploring the most recently discovered vertex and backtrack when necessary.

### Applications of DFS
- Finding paths in a graph.
- Detecting cycles.
- Finding connected components.
- Topological sorting.
- Classifying graph edges.

### Time Complexity
| Representation | Time Complexity |
|---|---|
| Adjacency List | O(V + E) |
| Adjacency Matrix | O(V²) |

Space Complexity: **O(V)** for the recursion stack or explicit stack.

---

## 6. DFS Example from the PDF

The PDF uses vertex **2** as the source and follows the adjacency-list order.

**DFS Traversal:**

2 → 8 → 0 → 9 → 1 → 3 → 4 → 5 → 6 → 7

DFS explores one path deeply and backtracks when no unvisited neighbour remains.

### DFS Path Tracking

The PDF uses a Pred[] array to store the parent of each visited vertex.

| Vertex | Parent (Pred) |
|---|---|
| 2 | -1 |
| 8 | 2 |
| 0 | 8 |
| 9 | 8 |
| 1 | 9 |
| 3 | 1 |
| 4 | 3 |
| 5 | 3 |
| 6 | 5 |
| 7 | 6 |

To find a path, start from the destination and repeatedly follow its parent until reaching the source. Reverse the sequence to get the path.

Example: Path to 7:

2 → 8 → 9 → 1 → 3 → 5 → 6 → 7

---

## 7. BFS vs DFS

| BFS | DFS |
|---|---|
| Breadth-wise traversal | Depth-wise traversal |
| Uses Queue | Uses Stack or recursion |
| FIFO | LIFO |
| Visits level by level | Explores deeply, then backtracks |
| Finds shortest path in unweighted graphs | Does not guarantee shortest path |
| Useful for level-wise exploration | Useful for cycle detection and deeper graph analysis |
| O(V + E) with adjacency list | O(V + E) with adjacency list |

---

## 8. DFS Vertex Colours and Attributes

DFS uses three colours to represent the exploration status of vertices.

| Colour | Meaning |
|---|---|
| White | Vertex not yet discovered |
| Gray | Vertex discovered and currently being explored |
| Black | Exploration of vertex is completed |

Each vertex has the following attributes:

- **color:** Current exploration status (white, gray or black).
- **π (pi):** Parent vertex in the DFS tree.
- **d:** Discovery time of the vertex.
- **f:** Finishing time of the vertex.

**Discovery time:** Time when a vertex is first visited.

**Finishing time:** Time when all neighbours of a vertex have been explored.

---

## 9. DFS Edge Classification

DFS classifies graph edges into four types.

![edges_in_dfs](imgs/edges_in_dfs.png)

### 1. Tree Edge
An edge that becomes part of the DFS traversal tree when a new vertex is discovered.

### 2. Back Edge
An edge from a vertex to one of its ancestors in the DFS tree, which is not a tree edge.

- In a directed graph, a back edge indicates a cycle.

### 3. Forward Edge
An edge from a vertex to its descendant in the DFS tree, which is not a tree edge.

### 4. Cross Edge
An edge connecting two vertices that are neither ancestors nor descendants of each other in the DFS tree.

### Quick Revision

| Edge Type | Meaning |
|---|---|
| Tree | Discovers a new vertex |
| Back | Connects to an ancestor |
| Forward | Connects to a descendant |
| Cross | Connects unrelated branches |

---

## 10. Important Complexity Summary

Let:
- V = Number of vertices
- E = Number of edges

| Operation | Complexity |
|---|---|
| Adjacency Matrix space | O(V²) |
| Adjacency List space | O(V + E) |
| Edge checking in matrix | O(1) |
| BFS using adjacency list | O(V + E) |
| BFS using adjacency matrix | O(V²) |
| DFS using adjacency list | O(V + E) |
| DFS using adjacency matrix | O(V²) |

## 11. Important Viva Questions

**Q1. What is graph traversal?**  
Visiting all vertices of a graph systematically.

**Q2. What is the difference between BFS and DFS?**  
BFS explores level by level using a queue, whereas DFS explores deeply using a stack or recursion.

**Q3. Which data structure is used in BFS?**  
Queue (FIFO).

**Q4. Which data structure is used in DFS?**  
Stack (LIFO) or recursion.

**Q5. Which algorithm finds the shortest path in an unweighted graph?**  
BFS.

**Q6. What is a connected component?**  
A maximal group of vertices in which every vertex is reachable from every other vertex.

**Q7. What is backtracking in DFS?**  
Returning to the previous vertex when no unvisited neighbour is available.

**Q8. What is a visited array?**  
An array that records whether a vertex has already been visited.

**Q9. What is the time complexity of BFS and DFS?**  
O(V + E) using an adjacency list.

**Q10. What is the difference between a dense and sparse graph?**  
A dense graph has many edges, while a sparse graph has relatively few edges.

**Q11. What is the purpose of the Pred[] array?**  
It stores the parent of each vertex and helps reconstruct paths.

**Q12. What happens when the BFS queue becomes empty?**  
BFS finishes because there are no more reachable unvisited vertices to explore.