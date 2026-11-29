# Linear-Time Sorting Algorithms

## 1. Introduction

- Linear-time sorting algorithms can sort elements in O(n) time under certain assumptions.
- Unlike comparison-based sorting, they do not always compare elements with each other.
- Main algorithms:
  1. Counting Sort
  2. Radix Sort
  3. Bucket Sort

## 2. Counting Sort
- Video Explination: [YT](https://www.youtube.com/shorts/L23mvYmkGqo)

**Definition:** Counting Sort sorts elements by counting how many times each value occurs and using these counts to place elements directly in their correct positions.

**Assumption:**
- Elements must be integers within a limited range, usually 0 to k.

**Working:**
1. Create an auxiliary array C to store the frequency of each value.
2. Count the occurrences of every input element.
3. Convert frequencies into cumulative counts.
4. Place elements into their correct positions in output array B.
5. Decrease the corresponding count after placing each element.

**Pseudocode:**

    CountingSort(A, B, k):
        Initialize C[0...k] = 0

        for each element x in A:
            C[x]++

        for i = 1 to k:
            C[i] = C[i] + C[i-1]

        for j = n down to 1:
            B[C[A[j]]] = A[j]
            C[A[j]]--

**Time Complexity:**
- Best, Average, Worst: O(n + k)
- If k = O(n), then O(n).

**Space Complexity:** O(n + k)

**Properties:**
- Stable sorting algorithm.
- Not an in-place algorithm.
- Does not use comparisons.
- Efficient when the value range is small.

**Limitation:** Not suitable when k is very large. For example, sorting 32-bit integers requires a huge counting array.

## 3. Radix Sort
- Video Explinatin: [YT](https://www.youtube.com/shorts/ZHjCj0Oz6hk)

**Definition:** Radix Sort is a non-comparative sorting algorithm that sorts numbers digit by digit.

**Key Idea:**
- Start sorting from the Least Significant Digit (LSD).
- Move towards the Most Significant Digit (MSD).
- Use a stable sorting algorithm, such as Counting Sort, for every digit.

**Working Example:**

Input: 329, 457, 657, 839, 436, 720, 355

1. Sort by units digit.
2. Sort by tens digit.
3. Sort by hundreds digit.

After all passes, the numbers are sorted.

**Pseudocode:**

    RadixSort(A, d):
        for i = 1 to d:
            StableSort(A) using digit i

Here, d = number of digits.

**Time Complexity:**

- One pass: O(n + k)
- Total: O(d(n + k)) or O(dn + dk)
- If d is constant and k = O(n), then O(n).

**Space Complexity:** O(n + k) when using Counting Sort.

**Properties:**
- Stable when the digit-wise sorting algorithm is stable.
- Not an in-place algorithm.
- Does not directly compare complete numbers.
- Fast and suitable for integers with a limited number of digits.

**Floating-Point Numbers:**
- Radix Sort can also sort floating-point numbers with suitable adaptations.
- Floating-point values have sign bits and fractional parts, making sorting more complicated.

## 4. Bucket Sort

**Definition:** Bucket Sort distributes elements into multiple buckets, sorts each bucket individually, and combines them to get the final sorted array.

**Assumption:**
- The input consists of n real numbers uniformly distributed in the range [0, 1).

**Working:**
1. Create n empty buckets.
2. Distribute each element into its appropriate bucket.
3. Sort each bucket, commonly using Insertion Sort.
4. Concatenate all buckets in order.

**Pseudocode:**

    BucketSort(A):
        Create n empty buckets

        for each element x in A:
            Insert x into its appropriate bucket

        for each bucket:
            Sort bucket using Insertion Sort

        Concatenate all buckets

**Time Complexity:**
- Best / Expected: O(n) under uniform distribution.
- Worst: O(n²), when many elements fall into the same bucket and Insertion Sort is used.

**Space Complexity:** O(n)

**Properties:**
- Efficient for uniformly distributed data.
- Uses extra buckets.
- Performance depends on data distribution.
- Similar idea to Hash Tables.

**Limitation:** Performance can degrade when data is highly skewed or concentrated in a few buckets.

## 5. Comparison of Linear-Time Sorting Algorithms

| Feature | Counting Sort | Radix Sort | Bucket Sort |
|---|---|---|---|
| Technique | Counts frequencies | Sorts digit by digit | Distributes into buckets |
| Input | Limited integer range | Numbers with digits | Uniformly distributed values |
| Time | O(n + k) | O(d(n + k)) | Expected O(n) |
| Stable | Yes | Yes, if stable sort is used | Depends on bucket sorting |
| In-place | No | No | No |
| Main dependency | Value range | Number of digits | Data distribution |

## 6. Comparison-Based Sorting Lower Bound

- Comparison-based sorting algorithms require at least Ω(n log n) comparisons in the general case.
- Counting Sort and Radix Sort can achieve linear time because they are non-comparison-based algorithms.
- There is no contradiction because the lower bound applies to comparison-based sorting.

## 7. Important Definitions

- **Stable Sort:** Maintains the relative order of equal elements.
- **In-place Sort:** Sorts data using O(1) extra auxiliary space.
- **LSD:** Least Significant Digit, the rightmost digit.
- **MSD:** Most Significant Digit, the leftmost digit.
- **Uniform Distribution:** Values are spread approximately evenly across a range.
- **Cumulative Count:** Running total of frequencies up to a particular value.

## 8. Important Complexity Summary

| Algorithm | Best Case | Average / Expected | Worst Case |
|---|---|---|---|
| Counting Sort | O(n + k) | O(n + k) | O(n + k) |
| Radix Sort | O(d(n + k)) | O(d(n + k)) | O(d(n + k)) |
| Bucket Sort | O(n) | O(n) | O(n²) |