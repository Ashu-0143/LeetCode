<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 1929. Concatenation of Array

**Difficulty:** Easy  |  **LeetCode:** [concatenation-of-array](https://leetcode.com/problems/concatenation-of-array/)
**Topics:** Array, Simulation

**Latest submission:** ✅ Accepted in Python3 — see [solution.py](solution.py)

## Problem Statement

Given an integer array `nums` of length `n`, you want to create an array `ans` of length `2n` where `ans[i] == nums[i]` and `ans[i + n] == nums[i]` for `0 <= i < n` (**0-indexed**).

Specifically, `ans` is the **concatenation** of two `nums` arrays.

Return *the array *`ans`.

 

**Example 1:**

```

**Input:** nums = [1,2,1]
**Output:** [1,2,1,1,2,1]
**Explanation:** The array ans is formed as follows:
- ans = [nums[0],nums[1],nums[2],nums[0],nums[1],nums[2]]
- ans = [1,2,1,1,2,1]
```

**Example 2:**

```

**Input:** nums = [1,3,2,1]
**Output:** [1,3,2,1,1,3,2,1]
**Explanation:** The array ans is formed as follows:
- ans = [nums[0],nums[1],nums[2],nums[3],nums[0],nums[1],nums[2],nums[3]]
- ans = [1,3,2,1,1,3,2,1]

```

 

**Constraints:**

- `n == nums.length`

- `1 <= n <= 1000`

- `1 <= nums[i] <= 1000`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-12-28 14:31 UTC | ✅ Accepted | Python3 | 0 ms | 19.4 MB | [view](submissions/1798468265_Accepted_2226706778.py) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

Source: [solution.py](solution.py).

_A code walkthrough will be added after reviewing the submitted implementation. This section is not a personal-notes field._

<!-- LC-SYNC:EXPLANATION:END -->
