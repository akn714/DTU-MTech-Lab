# Unit 2 – Divide and Conquer Approach

## 1. Divide and Conquer Paradigm

An algorithm design technique that solves a problem by breaking it into smaller subproblems.

**Three Steps:**
1. **Divide:** Break the problem into smaller subproblems.
2. **Conquer:** Solve subproblems recursively.
3. **Combine:** Combine their solutions to get the final answer.

- Recursion is used to solve subproblems.
- Recurrence relations are used to analyze running time.

---

## 2. Merge Sort

A sorting algorithm based on the Divide and Conquer approach.

**Working:**
1. Divide the array into two halves.
2. Recursively sort both halves.
3. Merge both sorted halves into one sorted array.
4. Continue until the complete array is sorted.

**Base Case:** An array containing 0 or 1 element is already sorted.

**Example:**

    [5, 2, 4, 6, 1, 3, 2, 6]
                 |
       [5, 2, 4, 6]  [1, 3, 2, 6]
                 |
           Divide until single elements
                 |
           Merge in sorted order
                 |
    [1, 2, 2, 3, 4, 5, 6, 6]

**Important Formula:**

T(n) = 2T(n/2) + O(n)

- Time Complexity: O(n log n)
- Space Complexity: O(n)
- Stable sorting algorithm.

**Relevant:** Used for efficiently sorting large datasets.

---

## 3. Multiplication of Two Complex Numbers

Consider two complex numbers:

Z1 = a + bi

Z2 = c + di

**Normal Multiplication:**

Z1 × Z2 = (ac - bd) + (bc + ad)i

The imaginary part can be calculated using:

bc + ad = (a + b)(c + d) - ac - bd

**Why is this useful?**

It reduces the number of multiplications from 4 to 3, using algebraic rearrangement.

---

## 4. Integer Multiplication using Divide and Conquer

Consider two n-bit integers x and y, where n is a power of 2.

Divide each integer into two halves:

x = 2^(n/2) xL + xR

y = 2^(n/2) yL + yR

Where:
- xL, yL = Left halves.
- xR, yR = Right halves.

**Normal Multiplication:**

xy = 2^n(xL × yL)
   + 2^(n/2)(xL × yR + xR × yL)
   + xR × yR

**Approach 1: Four Multiplications**

T(n) = 4T(n/2) + O(n)

**Approach 2: Optimized Three Multiplications**

Calculate only:

1. xL × yL
2. xR × yR
3. (xL + xR)(yL + yR)

Then:

xL × yR + xR × yL
= (xL + xR)(yL + yR) - xL × yL - xR × yR

**Optimized Recurrence:**

T(n) = 3T(n/2) + O(n)

**Relevant:** Reduces recursive multiplications and improves efficiency.

---

## 5. Matrix Multiplication

The product of two n × n matrices X and Y produces another matrix Z.

**Formula:**

Z = X × Y

Zij = Σ (Xik × Ykj), where k = 1 to n.

Each element of the result is calculated by taking the dot product of:
- ith row of matrix X.
- jth column of matrix Y.

### Divide and Conquer Matrix Multiplication

Divide both matrices into four n/2 × n/2 blocks:

X = [[A, B], [C, D]]

Y = [[E, F], [G, H]]

**Result:**

XY = [[AE + BG, AF + BH],
      [CE + DG, CF + DH]]

- Requires 8 recursive matrix multiplications.
- Requires additional O(n²) additions.

**Recurrence:**

T(n) = 8T(n/2) + O(n²)

**Time Complexity:** O(n³)

---

## 6. Strassen Matrix Multiplication

An optimized matrix multiplication algorithm that reduces recursive multiplications from 8 to 7.

**Seven Products:**

P1 = A(F - H)

P2 = (A + B)H

P3 = (C + D)E

P4 = D(G - E)

P5 = (A + D)(E + H)

P6 = (B - D)(G + H)

P7 = (A - C)(E + F)

**Final Result:**

XY = [[P5 + P4 - P2 + P6, P1 + P2],
      [P3 + P4, P1 + P5 - P3 - P7]]

**Recurrence:**

T(n) = 7T(n/2) + O(n²)

**Time Complexity:**

O(n^log₂7) ≈ O(n^2.81)

**Important Points:**
- Uses 7 recursive multiplications instead of 8.
- Uses additional matrix additions and subtractions.
- Faster asymptotically than conventional O(n³) multiplication.

**Relevant:** Efficient multiplication of large matrices.

---

## 7. Quick Sort

A sorting algorithm based on Divide and Conquer.

Unlike Merge Sort, Quick Sort uses a **Pivot** to divide the array.

**Working:**

1. Select a pivot element.
2. Partition the array around the pivot.
3. Elements smaller than or equal to the pivot go to the left.
4. Greater elements go to the right.
5. Recursively sort both partitions.

### Pivot Selection

Common strategies:
- First element.
- Last element.
- Middle element.
- Random element.

### Partition Algorithm (Lomuto Partition)

1. Select the last element as pivot.
2. Initialize i = low - 1.
3. Traverse the array using j.
4. If arr[j] <= pivot:
   - Increment i.
   - Swap arr[i] and arr[j].
5. Swap arr[i + 1] with the pivot.
6. Return i + 1 as the pivot index.

**Pseudocode:**

    QUICK_SORT(arr, low, high):
        if low < high:
            p = PARTITION(arr, low, high)
            QUICK_SORT(arr, low, p - 1)
            QUICK_SORT(arr, p + 1, high)
            
    PARTITION(arr, low, high):
        pivot = arr[high]
        i = low - 1

        for j = low to high - 1:
            if arr[j] <= pivot:
                i = i + 1
                swap arr[i] and arr[j]

        swap arr[i + 1] and arr[high]

        return i + 1

**Important Points:**
- Pivot determines the partition.
- Partitioning places the pivot in its correct position.
- Recursion sorts the remaining subarrays.

**Relevant:** Efficient in-place sorting using partitioning.

---

## 8. Binary Heap

A Binary Heap is a **Complete Binary Tree**.

- All levels are completely filled except possibly the last.
- The last level is filled from left to right.
- Every node has at most two children.

### Types of Binary Heap

**1. Max Heap**
- Parent >= Children.
- Maximum element is always at the root.
- Elements can be extracted in descending order.

**2. Min Heap**
- Parent <= Children.
- Minimum element is always at the root.
- Elements can be extracted in ascending order.

### Important Operations

| Operation | Explanation | Time Complexity |
|---|---|---|
| Insertion | Add an element while maintaining heap property | O(log n) |
| Deletion | Usually removes the root element | O(log n) |
| Heapify | Restores the heap property | O(log n) |
| Root Access | Access maximum/minimum element | O(1) |

**Why O(log n)?**

A complete binary tree has height O(log n), so operations that move along its height take logarithmic time.

### Array Representation (1-based Indexing)

For a node at index i:

- Parent(i) = floor(i / 2)
- Left Child = 2 × i
- Right Child = 2 × i + 1

---

## 9. Heapify Algorithm

Heapify ensures that a subtree satisfies the Max Heap property.

**Steps:**

1. Find the left child: 2 × i.
2. Find the right child: 2 × i + 1.
3. Find the largest among parent and children.
4. If the largest is not the parent:
   - Swap parent with the largest child.
   - Recursively heapify the affected subtree.

**Pseudocode:**

    HEAPIFY(A, i, n):
        left = 2 * i
        right = 2 * i + 1
        largest = i

        if left <= n and A[left] > A[largest]:
            largest = left

        if right <= n and A[right] > A[largest]:
            largest = right

        if largest != i:
            swap(A[i], A[largest])
            HEAPIFY(A, largest, n)

**Time Complexity:** O(log n)

**Relevant:** Maintains the Max Heap property after insertion or deletion.

---

## 10. Insertion in Max Heap

**Steps:**

1. Increase heap size by 1.
2. Insert the new element at the last position.
3. Compare it with its parent.
4. If the element is greater, swap them.
5. Repeat until the Max Heap property is restored.

**Pseudocode:**

    INSERT(A, key, n):
        n = n + 1
        A[n] = key
        i = n

        while i > 1 and A[PARENT(i)] < A[i]:
            swap(A[i], A[PARENT(i)])
            i = PARENT(i)

    PARENT(i):
        return floor(i / 2)

**Time Complexity:** O(log n)

**Relevant:** Adds a new element while maintaining the Max Heap property.

---

## 11. Deletion from Max Heap

Deletion removes the maximum element (root).

**Steps:**

1. Store the root element (maximum).
2. Replace the root with the last element.
3. Decrease heap size by 1.
4. Apply Heapify from the root.
5. Return the deleted maximum element.

**Pseudocode:**

    DELETE_MAX(A, n):
        if n < 1:
            error "Heap underflow"

        max = A[1]
        A[1] = A[n]
        n = n - 1
        HEAPIFY(A, 1, n)

        return max

**Time Complexity:** O(log n)

**Relevant:** Removes the maximum element while maintaining the Max Heap property.

---

## Quick Revision – Important Formulas

| Topic | Important Formula / Complexity |
|---|---|
| Divide and Conquer | Divide → Conquer → Combine |
| Merge Sort | T(n) = 2T(n/2) + O(n) |
| Merge Sort TC | O(n log n) |
| Complex Multiplication | 3 multiplications instead of 4 |
| Integer Multiplication | T(n) = 3T(n/2) + O(n) |
| Normal Matrix Multiplication | O(n³) |
| Matrix Multiplication (8 products) | T(n) = 8T(n/2) + O(n²) |
| Strassen Multiplication | T(n) = 7T(n/2) + O(n²) |
| Strassen TC | O(n^2.81) |
| Heap Insertion | O(log n) |
| Heap Deletion | O(log n) |
| Heapify | O(log n) |
| Heap Root Access | O(1) |