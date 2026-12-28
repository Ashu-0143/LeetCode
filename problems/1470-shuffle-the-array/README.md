<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 1470. Shuffle the Array

**Difficulty:** Easy  |  **LeetCode:** [shuffle-the-array](https://leetcode.com/problems/shuffle-the-array/)
**Topics:** Array

**Latest submission:** ✅ Accepted in Python3 — see [solution.py](solution.py)

## Problem Statement

Given the array `nums` consisting of `2n` elements in the form `[x_1,x_2,...,x_n,y_1,y_2,...,y_n]`.


*Return the array in the form* `[x_1,y_1,x_2,y_2,...,x_n,y_n]`.


 

**Example 1:**


```

**Input:** nums = [2,5,1,3,4,7], n = 3
**Output:** [2,3,5,4,1,7] 
**Explanation:** Since x_1=2, x_2=5, x_3=1, y_1=3, y_2=4, y_3=7 then the answer is [2,3,5,4,1,7].

```




**Example 2:**


```

**Input:** nums = [1,2,3,4,4,3,2,1], n = 4
**Output:** [1,4,2,3,3,2,4,1]

```




**Example 3:**


```

**Input:** nums = [1,1,2,2], n = 2
**Output:** [1,2,1,2]

```




 

**Constraints:**



- `1 <= n <= 500`

- `nums.length == 2n`

- `1 <= nums[i] <= 10^3`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-12-28 14:36 UTC | ✅ Accepted | Python3 | 66 ms | 19.3 MB | [view](submissions/1798468576_Accepted_2226710531.py) |
| 2026-09-03 02:06 UTC | ✅ Accepted | C | 8 ms | 12.4 MB | [view](submissions/1788401217_Accepted_2129068208.c) |
| 2026-09-03 02:06 UTC | ✅ Accepted | C | 16 ms | 12.3 MB | [view](submissions/1788401186_Accepted_2129067983.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function creates a new array by interleaving the two halves of the input. The first half is `x1, x2, ...`, and the second half is `y1, y2, ...`.

The loop uses `j` to read from the first half and `n` to read from the second half. It writes one value from each half into consecutive output positions. The code increments `i` inside the loop body as well as in the `for` update, so each iteration fills two output slots. It also increments `n` as it consumes the second half.

**Example:** `[2,5,1,3,4,7]` with `n = 3` becomes `[2,3,5,4,1,7]`.

**Complexity:** O(n) time and O(n) space for the returned array.

**Code note:** The index manipulation is compact but difficult to read. Separate output and input indexes would make the same operation clearer.

<!-- LC-SYNC:EXPLANATION:END -->
