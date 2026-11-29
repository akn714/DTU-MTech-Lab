# Unit – Binary Heap and Binomial Heap

## 1. Priority Queue

A Priority Queue is a data structure in which elements are processed according to their priority rather than insertion order.

**Basic Operations:**
- Insert(x): Insert an element.
- Find-Min: Return the minimum element.
- Delete-Min: Return and remove the minimum element.
- Decrease-Key: Reduce the key value of an element.

**Applications:**
- Dijkstra's shortest path algorithm.
- Prim's Minimum Spanning Tree (MST).
- Huffman Encoding.
- Heap Sort.
- Event-driven simulation.

---

## 2. Binary Heap

A Binary Heap is a **Complete Binary Tree** that follows the heap property.

**Complete Binary Tree:**
- All levels are completely filled except possibly the last.
- The last level is filled from left to right.

### Types of Binary Heap

**1. Min Heap**
- Parent <= Children.
- Minimum element is always at the root.

**2. Max Heap**
- Parent >= Children.
- Maximum element is always at the root.

**Important Properties:**
- Root contains the minimum (Min Heap) or maximum (Max Heap).
- A heap with N elements has height = floor(log2 N).

### Array Representation

A Binary Heap can be stored using an array without pointers.

For 1-based indexing:

- Parent(i) = floor(i / 2)
- Left(i) = 2i
- Right(i) = 2i + 1

**Relevant:** Array representation makes parent-child access easy and efficient.

---

## 3. Insertion in Binary Heap

**Steps:**
1. Insert the new element at the next available position.
2. Compare it with its parent.
3. If the heap property is violated, swap with the parent.
4. Repeat until the heap property is restored.

This process is called **Bubble Up**.

**Time Complexity:** O(log N)

**Why?** The element can move at most the height of the tree.

---

## 4. Decrease Key

Decrease-Key reduces the value of an existing element in a Min Heap.

**Steps:**
1. Update the element with the smaller value.
2. Compare it with its parent.
3. If it is smaller, swap with the parent.
4. Repeat until the heap property is restored.

**Time Complexity:** O(log N)

**Relevant:** Used in algorithms like Dijkstra's shortest path to update distances.

---

## 5. Delete Min

Delete-Min removes the minimum element from a Min Heap.

**Steps:**
1. Remove the root element.
2. Exchange the root with the rightmost leaf.
3. Remove the last element.
4. Compare the new root with its children.
5. Swap with the smaller child if necessary.
6. Repeat until the heap property is restored.

This process is called **Bubble Down** or **Heapify Down**.

**Time Complexity:** O(log N)

**Relevant:** Used to efficiently retrieve and remove the smallest element.

---

## 6. Heap Sort

Heap Sort is a sorting algorithm that uses a Binary Heap.

**Steps:**
1. Insert N elements into a Min Heap.
2. Perform N Delete-Min operations.
3. Store the removed elements in order.

**Time Complexity:** O(N log N)

**Space Complexity:** O(1) auxiliary space for the standard in-place Heap Sort implementation.

**Important:** The PDF describes Heap Sort using insertion followed by N Delete-Min operations, which takes O(N log N) time.

**Relevant:** Used for sorting elements efficiently using heap operations.

---

## 7. Union of Binary Heaps

Union combines two Binary Heaps (H1 and H2) into a single heap.

**Important Points:**
- Combines two heaps into one.
- No simple efficient solution for standard Binary Heaps.
- Requires approximately Ω(N) operations.

**Relevant:** This limitation motivates the use of more advanced heaps such as Binomial Heaps.

---

## 8. Binomial Tree

A Binomial Tree is a recursively defined tree represented by Bk, where k is its order.

![binomail_tree](imgs/binomail_tree.png)

**Recursive Definition:**
- B0 consists of a single node.
- Bk is formed by combining two B(k-1) trees.
- The root of one tree becomes the leftmost child of the other.

### Important Properties of Bk

| Property | Formula |
|---|---|
| Number of nodes | 2^k |
| Height | k |
| Degree of root | k |
| Nodes at depth i | C(k, i) |

Where:

C(k, i) = k! / (i! × (k-i)!)

**Important:**
- Deleting the root of Bk produces trees B(k-1), B(k-2), ..., B0.
- A binomial tree of order k contains exactly 2^k nodes.

**Relevant:** Binomial Trees are the basic building blocks of Binomial Heaps.

---

## 9. Binomial Heap

A Binomial Heap is a collection of Binomial Trees that follows specific properties.

**Two Main Properties:**

1. Every Binomial Tree follows the Min Heap property.
2. There can be at most one Binomial Tree of any particular order.

**Example:**

A heap containing 19 nodes:

19 = 16 + 2 + 1

19 = 2^4 + 2^1 + 2^0

Therefore, it contains:

- B4
- B1
- B0

**Important Properties:**
- Minimum element is present among the roots.
- Maximum number of trees = floor(log2 N) + 1.
- Maximum height = floor(log2 N).
- Tree orders correspond to the set bits in the binary representation of N.

**Relevant:** Supports efficient merging (union) of priority queues.

---

## 10. Binomial Heap Implementation

A Binomial Heap is generally implemented using linked structures.

Each node contains:

1. Key: Value stored in the node.
2. Degree: Number of children.
3. Parent: Pointer to parent node.
4. Child: Pointer to first child.
5. Sibling: Pointer to next sibling.

**Important Implementation Points:**
- Trees use Left-Child, Right-Sibling representation.
- Roots are connected using a linked list.
- Root list is ordered by increasing degree.

**Relevant:** These pointers allow efficient linking and merging of Binomial Trees.

---

## 11. Union of Binomial Heaps

Union combines two Binomial Heaps into one heap.

**Working:**
1. Merge the root lists of both heaps in increasing order of degree.
2. Check for trees having the same degree.
3. Link trees of equal degree.
4. The tree with the smaller root becomes the parent.
5. Continue until no two trees have the same degree.

**Important Concept: Binary Addition**

Union works similarly to binary addition.

Example:

19 = 10011
7  = 00111
     -----
26 = 11010

The resulting heap contains:

- B4
- B3
- B1

**Time Complexity:** O(log N)

**Relevant:** Binomial Heaps support efficient merging, unlike standard Binary Heaps.

---

## 12. Delete-Min in Binomial Heap

Removes the minimum element from the Binomial Heap.

**Steps:**
1. Find the root having the minimum key.
2. Remove that root.
3. Its children become separate Binomial Trees.
4. Form a new heap using these trees.
5. Perform Union with the remaining heap.

**Time Complexity:** O(log N)

**Relevant:** Efficiently removes the minimum element while maintaining the Binomial Heap properties.

---

## 13. Decrease Key in Binomial Heap

Reduces the key value of a node in a Binomial Heap.

**Steps:**
1. Decrease the key of the given node.
2. Compare it with its parent.
3. If the node is smaller than its parent, swap their keys.
4. Continue moving upward until the heap property is restored.

**Time Complexity:** O(log N)

**Relevant:** Used to update priorities efficiently, especially in graph algorithms.

---

## 14. Comparison of Priority Queue Implementations

| Operation | Binary Heap | Binomial Heap | Fibonacci Heap |
|---|---:|---:|---:|
| Make Heap | O(1) | O(1) | O(1) |
| Insert | O(log N) | O(log N) | O(1) |
| Find Min | O(1) | O(log N) | O(1) |
| Delete Min | O(log N) | O(log N) | O(log N) |
| Union | O(N) | O(log N) | O(1) |
| Decrease Key | O(log N) | O(log N) | O(1) |
| Delete | O(log N) | O(log N) | O(log N) |

*Note: The table follows the complexities given in the PDF.*

---

## Quick Revision – Important Formulas

| Concept | Formula |
|---|---|
| Binary Heap Height | floor(log2 N) |
| Parent(i) | floor(i / 2) |
| Left Child(i) | 2i |
| Right Child(i) | 2i + 1 |
| Binary Heap Insertion | O(log N) |
| Binary Heap Delete-Min | O(log N) |
| Heap Sort | O(N log N) |
| Binomial Tree Nodes | 2^k |
| Binomial Tree Height | k |
| Binomial Tree Root Degree | k |
| Nodes at Depth i | C(k, i) |
| Maximum Binomial Trees | floor(log2 N) + 1 |
| Binomial Heap Union | O(log N) |
| Binomial Heap Delete-Min | O(log N) |
| Binomial Heap Decrease-Key | O(log N) |