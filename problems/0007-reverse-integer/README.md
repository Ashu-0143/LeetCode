<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 7. Reverse Integer

**Difficulty:** Medium  |  **LeetCode:** [reverse-integer](https://leetcode.com/problems/reverse-integer/)
**Topics:** Math

**Latest submission:** ✅ Accepted in Python3 — see [solution.py](solution.py)

## Problem Statement

Given a signed 32-bit integer `x`, return `x`* with its digits reversed*. If reversing `x` causes the value to go outside the signed 32-bit integer range `[-2^31, 2^31 - 1]`, then return `0`.

**Assume the environment does not allow you to store 64-bit integers (signed or unsigned).**

 

**Example 1:**

```

**Input:** x = 123
**Output:** 321

```

**Example 2:**

```

**Input:** x = -123
**Output:** -321

```

**Example 3:**

```

**Input:** x = 120
**Output:** 21

```

 

**Constraints:**

- `-2^31 <= x <= 2^31 - 1`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-12-25 08:33 UTC | ✅ Accepted | Python3 | 0 ms | 19.2 MB | [view](submissions/1798187617_Accepted_2224444076.py) |
| 2026-12-25 08:25 UTC | Restrictions Failed | Python3 | N/A | N/A | [view](submissions/1798187126_Restrictions-Failed_2224440532.py) |
| 2026-12-25 08:23 UTC | Restrictions Failed | Python3 | N/A | N/A | [view](submissions/1798186981_Restrictions-Failed_2224439461.py) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

This Python solution reverses the digits by treating the number as text.

1. `str(x)` converts the integer to a string.
2. `[::-1]` reverses the characters.
3. `.replace("-", "")` removes the minus sign from its reversed position.
4. `limit` is set to the largest allowed positive or negative 32-bit magnitude.
5. If the reversed text has ten digits, it is compared with that limit. An out-of-range result returns `0`.
6. The text is converted to an integer and the original sign is applied.

**Example:** `-120` becomes `021`, then integer `21`, and finally `-21`.

**Complexity:** O(d) time and O(d) space for d digits.

**Code note:** Equal-length numeric strings can be compared lexicographically, which is how the boundary check works.

<!-- LC-SYNC:EXPLANATION:END -->
