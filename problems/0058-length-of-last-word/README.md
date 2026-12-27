<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 58. Length of Last Word

**Difficulty:** Easy  |  **LeetCode:** [length-of-last-word](https://leetcode.com/problems/length-of-last-word/)
**Topics:** String

**Latest submission:** ✅ Accepted in Python — see [solution.py](solution.py)

## Problem Statement

Given a string `s` consisting of words and spaces, return *the length of the **last** word in the string.*

A **word** is a maximal substring consisting of non-space characters only.

 

**Example 1:**

```

**Input:** s = "Hello World"
**Output:** 5
**Explanation:** The last word is "World" with length 5.

```

**Example 2:**

```

**Input:** s = "   fly me   to   the moon  "
**Output:** 4
**Explanation:** The last word is "moon" with length 4.

```

**Example 3:**

```

**Input:** s = "luffy is still joyboy"
**Output:** 6
**Explanation:** The last word is "joyboy" with length 6.

```

 

**Constraints:**

- `1 <= s.length <= 10^4`

- `s` consists of only English letters and spaces `' '`.

- There will be at least one word in `s`.

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-16 10:34 UTC | ✅ Accepted | Python | 0 ms | 12.4 MB | [view](submissions/1786876493_Accepted_2108854853.py) |
| 2026-08-16 10:33 UTC | 💥 Runtime Error | Python | N/A | N/A | [view](submissions/1786876380_Runtime-Error_2108852907.py) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function finds the last word by using Python string operations in one expression.

1. `strip()` removes spaces from the beginning and end of the sentence.
2. `split(' ')` divides the remaining text wherever there is a space.
3. `[-1]` selects the final piece, which is the last word.
4. `len(...)` returns the number of characters in that word.

**Example:** `"Hello World   "` becomes `"Hello World"` after `strip()`, and the last piece is `"World"`, whose length is 5.

**Complexity:** O(n) time and O(n) extra space because the string is stripped and split into a list.

**Code note:** This works for the problem's space-separated English words. Multiple spaces between words create empty list elements, but the final element is still the last word after the trailing spaces are stripped.

<!-- LC-SYNC:EXPLANATION:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function finds the last word with Python string operations. `strip()` removes spaces at the beginning and end. `split(' ')` divides the remaining text at spaces. `[-1]` selects the final piece, and `len(...)` returns its length.

**Example:** `"Hello World   "` becomes `"Hello World"`; the final piece is `"World"`, length 5.

**Complexity:** O(n) time and O(n) extra space for the stripped string and split list.

**Code note:** Multiple spaces between words create empty pieces, but the last non-trailing piece is still the final word.

<!-- LC-SYNC:EXPLANATION:END -->
