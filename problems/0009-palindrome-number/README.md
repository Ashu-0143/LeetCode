<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 9. Palindrome Number

**Difficulty:** Easy  |  **LeetCode:** [palindrome-number](https://leetcode.com/problems/palindrome-number/)
**Topics:** Math

**Latest submission:** ✅ Accepted in Python — see [solution.py](solution.py)

## Problem Statement

Given an integer `x`, return `true` if `x` is a **palindrome**, and `false` otherwise.

 

**Example 1:**

```

**Input:** x = 121
**Output:** true
**Explanation:** 121 reads as 121 from left to right and from right to left.

```

**Example 2:**

```

**Input:** x = -121
**Output:** false
**Explanation:** From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.

```

**Example 3:**

```

**Input:** x = 10
**Output:** false
**Explanation:** Reads 01 from right to left. Therefore it is not a palindrome.

```

 

**Constraints:**

- `-2^31 <= x <= 2^31 - 1`

 
**Follow up:** Could you solve it without converting the integer to a string?

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-28 12:14 UTC | ✅ Accepted | Python | 4 ms | 12.5 MB | [view](submissions/1787919271_Accepted_2122854815.py) |
| 2026-08-16 13:07 UTC | ✅ Accepted | C | 4 ms | 9.4 MB | [view](submissions/1786885636_Accepted_2109000020.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

This folder contains C and Python versions.

**C (`solution.c`):** `snprintf` converts the number into text. Two indexes, `start` and `end`, move toward the center while swapping characters. `atoi` converts the reversed text back to an integer, and the function compares it with the original number. The unused `str2` array has no effect.

**Python (`solution.py`):** It converts `x` to text, reverses the text with `[::-1]`, and compares the two strings.

**Example:** `121` reads the same in both directions, so the result is true; `123` returns false.

**Complexity:** O(d) time and O(d) extra space for d digits.

**Code note:** In C, a negative sign moves to the end of the reversed string; `atoi` then produces a value that does not equal the original negative number, so negative inputs correctly return false.

<!-- LC-SYNC:EXPLANATION:END -->
