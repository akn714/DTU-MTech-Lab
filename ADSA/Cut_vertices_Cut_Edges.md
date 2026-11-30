# Cut Vertices, Cut Edges and Biconnected Components

## 1. Articulation Points (Cut Vertices)

- An **articulation point** is a vertex whose removal disconnects a connected, undirected graph.
- Used to identify vulnerable points in networks.

### Brute-Force Approach
1. Remove each vertex one by one.
2. Check graph connectivity using BFS or DFS.
3. If the graph becomes disconnected, mark that vertex as an articulation point.
4. Restore the vertex.

**Time Complexity:** O(V × (V + E))

### DFS-Based Approach

Important properties:

1. **Root vertex:** It is an articulation point if it has at least 2 children in the DFS tree.
2. **Non-root vertex:** It is an articulation point if it has a child whose subtree cannot reach a proper ancestor of that vertex through a back edge.
3. **Leaf vertex:** A leaf of the DFS tree is never an articulation point.

### LOW Function

- LOW(u) represents the earliest discovered ancestor that can be reached from vertex u or its descendants using back edges.
- It helps determine whether a subtree has an alternative connection to an ancestor.

**Articulation Point Condition:**

For a non-root vertex u, if any child v satisfies:

    LOW(v) >= d[u]

Then u is an articulation point.

For the root, the condition is simply that it has at least two DFS-tree children.

### Updating LOW Values

During DFS:

- Initially: LOW(u) = d[u]
- After visiting a child v:

    LOW(u) = min(LOW(u), LOW(v))

- When a back edge from u to an ancestor v is found:

    LOW(u) = min(LOW(u), d[v])

Here, d[u] is the discovery time of u.

### DFS Algorithm for Articulation Points

    DFS(u):
        d[u] = LOW[u] = ++time

        for each v in Adj[u]:
            if v is unvisited:
                parent[v] = u
                DFS(v)

                LOW[u] = min(LOW[u], LOW[v])

                if u is root and u has at least 2 children:
                    mark u as AP

                else if u is not root and LOW[v] >= d[u]:
                    mark u as AP

            else if v != parent[u]:
                LOW[u] = min(LOW[u], d[v])

**Time Complexity:** O(V + E)

---

## 2. Bridges (Cut Edges)

- A **bridge** is an edge whose removal disconnects a connected graph.
- An edge is a bridge if and only if it does not belong to any simple cycle.

### Brute-Force Approach

1. Remove each edge one by one.
2. Check whether the graph remains connected using BFS or DFS.
3. If disconnected, mark that edge as a bridge.
4. Restore the edge.

**Time Complexity:** O(E × (V + E))

### DFS-Based Approach

- If a subtree has a back edge connecting it to an ancestor, its connecting tree edge cannot be a bridge.
- If a child subtree cannot reach the parent or any ancestor through a back edge, the connecting edge is a bridge.

**Bridge Condition:**

For a DFS tree edge (u, v), where u is the parent of v:

    LOW(v) > d[u]

If this condition is true, (u, v) is a bridge.

**Important Difference:**

- Articulation Point: LOW(v) >= d[u]
- Bridge: LOW(v) > d[u]

### DFS Algorithm for Bridges

    DFS(u):
        d[u] = LOW[u] = ++time

        for each v in Adj[u]:
            if v is unvisited:
                parent[v] = u
                DFS(v)

                LOW[u] = min(LOW[u], LOW[v])

                if LOW[v] > d[u]:
                    mark (u, v) as Bridge

            else if v != parent[u]:
                LOW[u] = min(LOW[u], d[v])

**Time Complexity:** O(V + E)

---

## 3. Biconnected Components

- A **biconnected component** is a maximal connected subgraph that remains connected even after removing any single vertex and its incident edges.
- There are at least two distinct paths between any pair of vertices in a biconnected component.
- Two biconnected components cannot share an edge, but they can share a vertex.
- A common vertex shared by multiple biconnected components is an articulation point.
- If a graph has no articulation points, it is biconnected.

### Finding Biconnected Components

DFS is used along with a stack:

1. During DFS, push every visited tree edge and back edge onto an edge stack.
2. After completing the DFS of a child v of u, check:

       LOW(v) >= d[u]

3. If true, pop edges from the stack until edge (u, v) is reached.
4. These popped edges form one biconnected component.
5. At the root, output any remaining edges as a component.

**Time Complexity:** O(V + E)

---

## 4. Depth-First Search (DFS)

- DFS explores as deeply as possible before backtracking.
- It explores edges from the most recently discovered vertex that still has unexplored edges.
- When all adjacent vertices are explored, it backtracks to its parent.

### Vertex Colors

| Color | Meaning |
|---|---|
| White | Not visited |
| Gray | Discovered, exploration in progress |
| Black | Exploration completed |

### DFS Vertex Attributes

- **color:** Current exploration status.
- **π (parent):** Vertex from which the current vertex was discovered.
- **d:** Discovery time.
- **f:** Finishing time.

### DFS Edge Types

1. **Tree Edge:** Edge used to discover a new vertex; becomes part of the DFS tree.
2. **Back Edge:** Edge connecting a vertex to one of its ancestors in the DFS tree.
3. **Forward Edge:** Edge connecting a vertex to its descendant, but not part of the DFS tree.
4. **Cross Edge:** Edge connecting vertices that are neither ancestors nor descendants of each other.

**Important:** In a directed graph, the presence of a back edge indicates a cycle.

### DFS Pseudocode

    DFS(G):
        for each vertex u:
            color[u] = WHITE
            parent[u] = NIL

        time = 0

        for each vertex u:
            if color[u] == WHITE:
                DFS_VISIT(u)

    DFS_VISIT(u):
        time = time + 1
        d[u] = time
        color[u] = GRAY

        for each v in Adj[u]:
            if color[v] == WHITE:
                parent[v] = u
                DFS_VISIT(v)

        color[u] = BLACK
        time = time + 1
        f[u] = time

**Time Complexity:** O(V + E)

---

## 5. DFS Discovery and Finishing Times

Every vertex gets two timestamps:

- **Discovery time (d):** When DFS first visits the vertex.
- **Finishing time (f):** When DFS completes exploring all its adjacent vertices.

Important properties:

- A vertex is discovered before its descendants.
- A vertex finishes after all its descendants have finished.
- For a back edge, the destination ancestor has a smaller discovery time.

Example: If a vertex has timestamps 2/5, its discovery time is 2 and finishing time is 5.

---

## 6. Directed Acyclic Graph (DAG)

- A **DAG** is a directed graph that contains no directed cycles.
- A graph is acyclic if DFS produces no back edges.
- DAGs are useful in scheduling and dependency-based problems.

---

## 7. Topological Sorting

- Topological sorting is a linear ordering of vertices in a DAG.
- For every directed edge (u, v), u must appear before v in the ordering.
- A DAG can have multiple valid topological orderings.

### DFS-Based Algorithm

1. Perform DFS on the graph.
2. Calculate the finishing time of every vertex.
3. Insert each vertex at the front of a linked list when it finishes.
4. Return the list as the topological ordering.

**Key Formula:**

For every directed edge (u, v):

    f[u] > f[v]

Therefore, vertices are arranged in decreasing order of finishing time.

**Time Complexity:** O(V + E)

**Application:** Scheduling tasks where one task must be completed before another.

---

## 8. Strongly Connected Components (SCC)

- A **strongly connected component** of a directed graph is a maximal set of vertices in which every vertex is reachable from every other vertex.
- A component graph is formed by collapsing each strongly connected component into a single vertex.
- The component graph is always a DAG.

### Kosaraju's Algorithm

The algorithm uses two DFS traversals.

1. Perform DFS on the original graph G and calculate finishing times of all vertices.
2. Construct the transpose graph GT by reversing every edge.
3. Perform DFS on GT, considering vertices in decreasing order of finishing times obtained in Step 1.
4. Each DFS tree formed in Step 3 represents one strongly connected component.

### Example from PDF

The given graph contains four SCCs:

- {a, b, e}
- {c, d}
- {f, g}
- {h}

After collapsing these components into single vertices, the resulting component graph is a DAG.

### Time Complexity

- First DFS: O(V + E)
- Transpose graph: O(V + E)
- Second DFS: O(V + E)

**Overall Time Complexity:**

    O(V + E)

---

## 9. Quick Comparison

| Concept | Meaning | DFS Condition |
|---|---|---|
| Articulation Point | Vertex whose removal disconnects graph | LOW(v) >= d[u] |
| Bridge | Edge whose removal disconnects graph | LOW(v) > d[u] |
| Biconnected Component | Maximal subgraph with no articulation point inside it | Edge stack + LOW(v) >= d[u] |
| Topological Sort | Ordering of vertices in a DAG | Decreasing finishing time |
| Strongly Connected Component | Maximal mutually reachable vertex set | Two DFS traversals |

## 10. Applications of DFS

**Undirected Graphs:**
- Finding connected components.
- Finding articulation points.
- Finding bridges.
- Finding biconnected components.
- Checking connectivity properties.

**Directed Graphs:**
- Finding cycles.
- Topological sorting.
- Finding strongly connected components.
- Checking connectivity properties.