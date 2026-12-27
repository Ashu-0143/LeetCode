<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 231. Power of Two

**Difficulty:** Easy  |  **LeetCode:** [power-of-two](https://leetcode.com/problems/power-of-two/)
**Topics:** Math, Bit Manipulation, Recursion

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

Given an integer `n`, return *`true` if it is a power of two. Otherwise, return `false`*.

An integer `n` is a power of two, if there exists an integer `x` such that `n == 2^x`.

 

**Example 1:**

```

**Input:** n = 1
**Output:** true
**Explanation: **2^0 = 1

```

**Example 2:**

```

**Input:** n = 16
**Output:** true
**Explanation: **2^4 = 16

```

**Example 3:**

```

**Input:** n = 3
**Output:** false

```

 

**Constraints:**

- `-2^31 <= n <= 2^31 - 1`

 
**Follow up:** Could you solve it without loops/recursion?

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-16 10:12 UTC | ✅ Accepted | C | 0 ms | 8.8 MB | [view](submissions/1786875122_Accepted_2108832828.c) |
| 2026-08-16 10:11 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786875085_Wrong-Answer_2108832218.c) |
| 2026-08-16 10:05 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786874720_Wrong-Answer_2108826312.c) |
| 2026-08-16 10:04 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786874675_Wrong-Answer_2108825582.c) |
| 2026-08-16 08:54 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786870453_Wrong-Answer_2108762183.c) |
| 2026-08-16 08:53 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786870407_Wrong-Answer_2108761532.c) |
| 2026-08-16 08:32 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786869120_Wrong-Answer_2108743997.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function checks whether `n` is a power of two.

1. It immediately accepts 1 and 2.
2. It rejects odd values other than 1, because larger powers of two are even.
3. It also rejects values whose half is odd.
4. For the remaining values, it tests `pow(2, i)` for increasing `i` until the value matches `n` or the loop ends.
5. It returns true when a match is found, otherwise false.

**Example:** For 16, it finds `2⁴ = 16`; for 12, no tested power matches.

**Complexity:** O(log n) loop iterations and O(1) extra space.

**Code note:** `pow` uses floating-point arithmetic. For integer checks, `n > 0 && (n & (n - 1)) == 0` is simpler and avoids floating-point comparison.

<!-- LC-SYNC:EXPLANATION:END -->
