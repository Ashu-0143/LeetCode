<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 48. Rotate Image

**Difficulty:** Medium  |  **LeetCode:** [rotate-image](https://leetcode.com/problems/rotate-image/)
**Topics:** Array, Math, Matrix

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

You are given an `n x n` 2D `matrix` representing an image, rotate the image by **90** degrees (clockwise).

You have to rotate the image **in-place**, which means you have to modify the input 2D matrix directly. **DO NOT** allocate another 2D matrix and do the rotation.

 

**Example 1:**

*[image omitted — view on LeetCode]*

```

**Input:** matrix = [[1,2,3],[4,5,6],[7,8,9]]
**Output:** [[7,4,1],[8,5,2],[9,6,3]]

```

**Example 2:**

*[image omitted — view on LeetCode]*

```

**Input:** matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
**Output:** [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]

```

 

**Constraints:**

- `n == matrix.length == matrix[i].length`

- `1 <= n <= 20`

- `-1000 <= matrix[i][j] <= 1000`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-09-12 14:43 UTC | ✅ Accepted | C | 0 ms | 11 MB | [view](submissions/1789224231_Accepted_2139604038.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function rotates the square matrix 90 degrees clockwise in place, without creating another matrix.

It performs two operations on every row/column:

1. **Transpose the matrix:** The nested `i` and `j` loops visit only positions above the main diagonal (`j = i + 1`). Each `matrix[i][j]` is swapped with `matrix[j][i]`. Rows become columns.
2. **Reverse each row:** The `k` loop swaps the leftmost and rightmost values, then moves inward. This reverses each row.

**Example:** `[[1,2],[3,4]]` becomes `[[1,3],[2,4]]` after transposing, then `[[3,1],[4,2]]` after reversing rows.

**Complexity:** O(n²) time and O(1) extra space for an n × n matrix.

**Code note:** `*matrixColSize = matrixSize` reports that each row still has n columns.

<!-- LC-SYNC:EXPLANATION:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function rotates a square matrix 90 degrees clockwise in place.

1. **Transpose:** The nested loops visit positions above the main diagonal and swap `matrix[i][j]` with `matrix[j][i]`. Rows become columns.
2. **Reverse each row:** The `k` loop swaps the leftmost and rightmost values, then moves inward.

**Example:** `[[1,2],[3,4]]` becomes `[[1,3],[2,4]]` after transposing, then `[[3,1],[4,2]]` after reversing rows.

**Complexity:** O(n²) time and O(1) extra space for an n × n matrix.

**Code note:** `*matrixColSize = matrixSize` reports that each row still has n columns.

<!-- LC-SYNC:EXPLANATION:END -->
