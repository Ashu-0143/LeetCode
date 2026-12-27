<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 3898. Find the Degree of Each Vertex

**Difficulty:** Easy  |  **LeetCode:** [find-the-degree-of-each-vertex](https://leetcode.com/problems/find-the-degree-of-each-vertex/)
**Topics:** Array, Graph Theory, Matrix

**Latest submission:** ✅ Accepted in Python — see [solution.py](solution.py)

## Problem Statement

You are given a 2D integer array `matrix` of size `n x n` representing the adjacency matrix of an undirected graph with `n` vertices labeled from 0 to `n - 1`.

- `matrix[i][j] = 1` indicates that there is an edge between vertices `i` and `j`.

- `matrix[i][j] = 0` indicates that there is no edge between vertices `i` and `j`.

The **degree** of a vertex is the number of edges connected to it.

Return an integer array `ans` of size `n` where `ans[i]` represents the degree of vertex `i`.

 

**Example 1:**

*[image omitted — view on LeetCode]*

**Input:** matrix = [[0,1,1],[1,0,1],[1,1,0]]

**Output:** [2,2,2]

**Explanation:**

- Vertex 0 is connected to vertices 1 and 2, so its degree is 2.

- Vertex 1 is connected to vertices 0 and 2, so its degree is 2.

- Vertex 2 is connected to vertices 0 and 1, so its degree is 2.

Thus, the answer is `[2, 2, 2]`.

**Example 2:**

*[image omitted — view on LeetCode]*

**Input:** matrix = [[0,1,0],[1,0,0],[0,0,0]]

**Output:** [1,1,0]

**Explanation:**

- Vertex 0 is connected to vertex 1, so its degree is 1.

- Vertex 1 is connected to vertex 0, so its degree is 1.

- Vertex 2 is not connected to any vertex, so its degree is 0.

Thus, the answer is `[1, 1, 0]`.

**Example 3:**

**Input:** matrix = [[0]]

**Output:** [0]

**Explanation:**

There is only one vertex and it has no edges connected to it. Thus, the answer is `[0]`.

 

**Constraints:**

- `1 <= n == matrix.length == matrix[i].length <= 100`​​​​​​​

- `​​​​​​​matrix[i][i] == 0`

- `matrix[i][j]` is either 0 or 1

- `matrix[i][j] == matrix[j][i]`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-09-20 06:34 UTC | ✅ Accepted | Python | 3 ms | 12.7 MB | [view](submissions/1789886060_Accepted_2147400649.py) |
| 2026-09-20 06:33 UTC | ✅ Accepted | Python | 8 ms | 12.7 MB | [view](submissions/1789885992_Accepted_2147399630.py) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The method treats `m` as an adjacency matrix and calculates the degree of every vertex by adding the values in each row.

1. `enumerate(m)` gives both the row index `i` and the row itself `j`.
2. `sum(j)` adds the entries in that row. In an unweighted adjacency matrix, each 1 represents an edge connected to that vertex.
3. The code replaces `m[i]` with that row sum.
4. After all rows are processed, `m` contains the degree of each vertex and is returned.

**Example:** For `[[0,1,1],[1,0,0],[1,0,0]]`, the row sums are `[2,1,1]`, so those are the vertex degrees.

**Complexity:** O(V²) time for a V × V matrix and O(1) extra space beyond the returned/mutated matrix.

**Code note:** The function modifies the input matrix in place; after the call, the original adjacency rows have been replaced by degree values.

<!-- LC-SYNC:EXPLANATION:END -->
