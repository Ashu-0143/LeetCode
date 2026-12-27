<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 202. Happy Number

**Difficulty:** Easy  |  **LeetCode:** [happy-number](https://leetcode.com/problems/happy-number/)
**Topics:** Hash Table, Math, Two Pointers, Floyd's Cycle Finding Algorithm

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

Write an algorithm to determine if a number `n` is happy.

A **happy number** is a number defined by the following process:

- Starting with any positive integer, replace the number by the sum of the squares of its digits.

- Repeat the process until the number equals 1 (where it will stay), or it **loops endlessly in a cycle** which does not include 1.

- Those numbers for which this process **ends in 1** are happy.

Return `true` *if* `n` *is a happy number, and* `false` *if not*.

 

**Example 1:**

```

**Input:** n = 19
**Output:** true
**Explanation:**
1^2 + 9^2 = 82
8^2 + 2^2 = 68
6^2 + 8^2 = 100
1^2 + 0^2 + 0^2 = 1

```

**Example 2:**

```

**Input:** n = 2
**Output:** false

```

 

**Constraints:**

- `1 <= n <= 2^31 - 1`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-23 10:20 UTC | ✅ Accepted | C | 0 ms | 8.5 MB | [view](submissions/1787480442_Accepted_2117209557.c) |
| 2026-08-23 10:19 UTC | ✅ Accepted | C | 76 ms | 8.5 MB | [view](submissions/1787480362_Accepted_2117208322.c) |
| 2026-08-23 09:44 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787478250_Wrong-Answer_2117177305.c) |
| 2026-08-23 09:42 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787478165_Wrong-Answer_2117176062.c) |
| 2026-08-23 04:30 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787459406_Wrong-Answer_2116905976.c) |
| 2026-08-23 04:28 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787459317_Wrong-Answer_2116904933.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The intended idea is to repeatedly replace a number with the sum of the squares of its digits, stopping if the value becomes 1. If the process repeats a value, it is in a cycle and the number is not happy.

In this implementation:

1. `snprintf` turns the current number into digit characters in `str`.
2. The loop converts each character back to a digit with `str[i] - '0'`.
3. It squares each digit and adds the squares into `temp`.
4. It uses `temp % 9` as an index into `strr` and stores the value there to try to detect a repeat.
5. It converts the new sum back into text and repeats until `temp` becomes 1.

**Example of the intended transformation:** `19 → 1² + 9² = 82 → 8² + 2² = 68 → 6² + 8² = 100 → 1`.

**Important code issues:** `temp` is read in the `while` condition before it is initialized, and `strr` is never initialized. Both make the C program's behavior undefined. Also, using only `temp % 9` as the repeat-table index can overwrite or confuse different values. This implementation needs fixes before it can be relied on.

**Intended complexity:** Each digit-square pass is O(d), where d is the number of digits; cycle detection should use a properly initialized set or Floyd's cycle method.

<!-- LC-SYNC:EXPLANATION:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The intended idea is to repeatedly replace a number with the sum of the squares of its digits. The process ends successfully if the value becomes 1; if a value repeats, the process is stuck in a cycle.

In this code, `snprintf` converts the current number to text. The loop converts each character back to a digit with `str[i] - '0'`, squares it, and adds it to `temp`. The result is converted back to text and processed again. `strr` is intended to help detect repeated values by storing sums at an index derived from `temp % 9`.

**Example of the intended transformation:** `19 → 82 → 68 → 100 → 1`.

**Important code issues:** `temp` is read in the `while` condition before it is initialized, and `strr` is never initialized. Both cause undefined behavior in C. Using only `temp % 9` as the repeat-table index can also confuse different values. This implementation needs correction before it can be relied on.

**Intended complexity:** Each digit-square pass is O(d), where d is the number of digits. A correct version can use a set or Floyd's cycle detection.

<!-- LC-SYNC:EXPLANATION:END -->
