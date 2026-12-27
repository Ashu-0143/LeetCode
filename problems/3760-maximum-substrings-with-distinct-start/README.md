<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 3760. Maximum Substrings With Distinct Start

**Difficulty:** Medium  |  **LeetCode:** [maximum-substrings-with-distinct-start](https://leetcode.com/problems/maximum-substrings-with-distinct-start/)
**Topics:** Hash Table, String

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

You are given a string `s` consisting of lowercase English letters.

Return an integer denoting the **maximum** number of substrings you can split `s` into such that each **substring** starts with a **distinct** character (i.e., no two substrings start with the same character).

 

**Example 1:**

**Input:** s = "abab"

**Output:** 2

**Explanation:**

- Split `"abab"` into `"a"` and `"bab"`.

- Each substring starts with a distinct character i.e `'a'` and `'b'`. Thus, the answer is 2.

**Example 2:**

**Input:** s = "abcd"

**Output:** 4

**Explanation:**

- Split `"abcd"` into `"a"`, `"b"`, `"c"`, and `"d"`.

- Each substring starts with a distinct character. Thus, the answer is 4.

**Example 3:**

**Input:** s = "aaaa"

**Output:** 1

**Explanation:**

- All characters in `"aaaa"` are `'a'`.

- Only one substring can start with `'a'`. Thus, the answer is 1.

 

**Constraints:**

- `1 <= s.length <= 10^5`

- `s` consists of lowercase English letters.

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-09-13 05:18 UTC | ✅ Accepted | C | 8 ms | 13.3 MB | [view](submissions/1789276725_Accepted_2140272467.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function counts how many different lowercase letters appear in the input string.

1. `a[26]` is a 26-element array initialized to zero. Each slot records whether a letter has already appeared.
2. The loop reads the string one character at a time until the null terminator.
3. `s[i] % 26` maps each lowercase English letter to a slot from 0 to 25. If that slot is still zero, the code marks it as seen and increments `c`.
4. If the letter was already seen, it does not increase the count again.
5. The function returns `c`, the number of distinct letters.

**Example:** For `"abac"`, the first `a`, `b`, and `c` each increase the count; the second `a` is ignored. The result is 3.

**Complexity:** O(n) time and O(1) extra space (the fixed 26-element array).

**Code note:** The `% 26` mapping works as a one-to-one mapping for lowercase ASCII letters. It would not be a safe general mapping for arbitrary character sets.

<!-- LC-SYNC:EXPLANATION:END -->
