<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 20. Valid Parentheses

**Difficulty:** Easy  |  **LeetCode:** [valid-parentheses](https://leetcode.com/problems/valid-parentheses/)
**Topics:** String, Stack, Bracket Sequences

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`, determine if the input string is valid.

An input string is valid if:

1. Open brackets must be closed by the same type of brackets.

2. Open brackets must be closed in the correct order.

3. Every close bracket has a corresponding open bracket of the same type.

 

**Example 1:**

**Input:** s = "()"

**Output:** true

**Example 2:**

**Input:** s = "()[]{}"

**Output:** true

**Example 3:**

**Input:** s = "(]"

**Output:** false

**Example 4:**

**Input:** s = "([])"

**Output:** true

**Example 5:**

**Input:** s = "([)]"

**Output:** false

 

**Constraints:**

- `1 <= s.length <= 10^4`

- `s` consists of parentheses only `'()[]{}'`.

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-15 16:07 UTC | ✅ Accepted | C | 0 ms | 9.3 MB | [view](submissions/1786810075_Accepted_2107959785.c) |
| 2026-08-15 16:07 UTC | 💥 Runtime Error | C | N/A | N/A | [view](submissions/1786810061_Runtime-Error_2107959542.c) |
| 2026-08-15 16:07 UTC | 💥 Runtime Error | C | N/A | N/A | [view](submissions/1786810048_Runtime-Error_2107959265.c) |
| 2026-08-15 15:59 UTC | 💥 Runtime Error | C | N/A | N/A | [view](submissions/1786809560_Runtime-Error_2107948180.c) |
| 2026-08-15 15:58 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786809492_Wrong-Answer_2107945993.c) |
| 2026-08-15 15:55 UTC | 💥 Runtime Error | C | N/A | N/A | [view](submissions/1786809333_Runtime-Error_2107941238.c) |
| 2026-08-15 15:43 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786808632_Wrong-Answer_2107920572.c) |
| 2026-08-15 15:37 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786808240_Wrong-Answer_2107908856.c) |
| 2026-08-15 15:34 UTC | 💥 Runtime Error | C | N/A | N/A | [view](submissions/1786808074_Runtime-Error_2107903954.c) |
| 2026-08-15 14:57 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786805878_Wrong-Answer_2107829988.c) |
| 2026-08-15 14:57 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786805862_Wrong-Answer_2107829418.c) |
| 2026-08-15 14:52 UTC | 💥 Runtime Error | C | N/A | N/A | [view](submissions/1786805544_Runtime-Error_2107817195.c) |
| 2026-08-15 14:52 UTC | 💥 Runtime Error | C | N/A | N/A | [view](submissions/1786805533_Runtime-Error_2107816799.c) |
| 2026-08-15 14:49 UTC | 💥 Runtime Error | C | N/A | N/A | [view](submissions/1786805375_Runtime-Error_2107810567.c) |
| 2026-08-15 14:49 UTC | 💥 Runtime Error | C | N/A | N/A | [view](submissions/1786805342_Runtime-Error_2107809247.c) |
| 2026-08-15 14:32 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1786804348_Wrong-Answer_2107759985.c) |
| 2026-08-15 12:44 UTC | 🛠️ Compile Error | C | N/A | N/A | [view](submissions/1786797863_Compile-Error_2107647894.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function uses an array as a stack to remember opening brackets.

1. It rejects odd-length strings, because brackets must be paired.
2. It rejects a string that starts with a closing bracket.
3. When it sees `(`, `[` or `{`, it pushes that character by increasing `top`.
4. When it sees a closing bracket, it checks the most recently pushed opening bracket. The types must match. If they do, it pops by decreasing `top`; otherwise it returns false.
5. At the end, `top` must be `-1`. Any remaining opening bracket means the string is unbalanced.

**Example:** `([])` pushes `(`, pushes `[`, pops `[`, then pops `(`. The stack is empty, so it returns true.

**Complexity:** O(n) time and O(n) stack space.

**Code note:** The loop also visits the terminating `\\0`, which does not change the stack. The final `printf` is debugging output, not part of the algorithm.

<!-- LC-SYNC:EXPLANATION:END -->
