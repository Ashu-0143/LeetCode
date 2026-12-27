<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 1. Two Sum

**Difficulty:** Easy  |  **LeetCode:** [two-sum](https://leetcode.com/problems/two-sum/)
**Topics:** Array, Hash Table

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

You are given an array of integers `nums` and an integer `target`, return *indices of the two numbers such that they add up to `target`*.

You may assume that each input would have ***exactly* one solution**, and you may not use the *same* element twice.

You can return the answer in any order.

 

**Example 1:**

```

**Input:** nums = [2,7,11,15], target = 9
**Output:** [0,1]
**Explanation:** Because nums[0] + nums[1] == 9, we return [0, 1].

```

**Example 2:**

```

**Input:** nums = [3,2,4], target = 6
**Output:** [1,2]

```

**Example 3:**

```

**Input:** nums = [3,3], target = 6
**Output:** [0,1]

```

 

**Constraints:**

- `2 <= nums.length <= 10^4`

- `-10^9 <= nums[i] <= 10^9`

- `-10^9 <= target <= 10^9`

- **Only one valid answer exists.**

 
**Follow-up: **Can you come up with an algorithm that is less than `O(n^2)` time complexity?

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-27 02:02 UTC | ✅ Accepted | C | 99 ms | 9.5 MB | [view](submissions/1787796159_Accepted_2121387369.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function checks every possible pair of array positions until it finds two values whose sum equals `target`.

1. It allocates space for two answer indices and initializes them to zero.
2. The outer loop chooses the first index `i`.
3. The inner loop starts at `i + 1`, so it only checks elements after the first one. This avoids using the same element twice and avoids checking the same pair in reverse order.
4. It adds `nums[i]` and `nums[j]`. When the sum matches `target`, it stores both indices, sets `*returnSize` to `2`, and returns the array.

**Example:** For `[2, 7, 11, 15]` with target `9`, it checks `2 + 7`, finds `9`, and returns `[0, 1]`.

**Complexity:** O(n²) time in the worst case; O(1) auxiliary space, excluding the two-element result allocation.

**Code note:** It assumes a solution exists. If none is found, it returns `[0, 0]` without setting `*returnSize`.

<!-- LC-SYNC:EXPLANATION:END -->
