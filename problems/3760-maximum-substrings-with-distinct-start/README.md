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

<!-- LC-SYNC:PERSONAL:START — write freely below, this section is never touched by sync -->

## Solution reference

This section is generated from recorded submissions. It describes the files and concepts available in this repository without guessing at the author's personal reasoning.

- **Accepted language:** C
- **Solution file:** [solution.c](solution.c)
- **LeetCode topics:** Hash Table, String

### Review notes

- Check the constraints and edge cases in the problem statement.
- Read the linked implementation to see how the recorded solution handles the problem.
- Work out time and space complexity from the actual implementation before treating it as an optimized approach.

<!-- LC-SYNC:PERSONAL:END -->
