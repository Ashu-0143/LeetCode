<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 14. Longest Common Prefix

**Difficulty:** Easy  |  **LeetCode:** [longest-common-prefix](https://leetcode.com/problems/longest-common-prefix/)
**Topics:** Array, String, Trie

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string `""`.

 

**Example 1:**

```

**Input:** strs = ["flower","flow","flight"]
**Output:** "fl"

```

**Example 2:**

```

**Input:** strs = ["dog","racecar","car"]
**Output:** ""
**Explanation:** There is no common prefix among the input strings.

```

 

**Constraints:**

- `1 <= strs.length <= 200`

- `0 <= strs[i].length <= 200`

- `strs[i]` consists of only lowercase English letters if it is non-empty.

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-19 02:26 UTC | ✅ Accepted | C | 0 ms | 8.6 MB | [view](submissions/1787106373_Accepted_2112109047.c) |
| 2026-08-17 13:16 UTC | 🛠️ Compile Error | C | N/A | N/A | [view](submissions/1786972609_Compile-Error_2110159359.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function uses the first string as its working prefix. For each other string, it compares characters with the first string. When characters differ at a position, it writes `\\0` into the first string at that position. The returned C string therefore ends at the first mismatch.

**Example:** With `flower`, `flow`, and `flight`, the first two positions match (`f`, `l`), then the next position differs. The first string becomes `fl\\0wer`, and the returned prefix is `fl`.

**Important code issue:** `small` is declared but never initialized before `if (tmp < small)`. Reading an uninitialized local variable is undefined behavior in C. The value is also not used to limit the later comparisons. This implementation should be corrected before being treated as reliable.

**Intended complexity:** A normal character-by-character comparison is O(total characters examined) time and O(1) extra space. The current code has undefined behavior because of `small`.

<!-- LC-SYNC:EXPLANATION:END -->
