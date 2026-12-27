<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 66. Plus One

**Difficulty:** Easy  |  **LeetCode:** [plus-one](https://leetcode.com/problems/plus-one/)
**Topics:** Array, Math

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

You are given a **large integer** represented as an integer array `digits`, where each `digits[i]` is the `i^th` digit of the integer. The digits are ordered from most significant to least significant in left-to-right order. The large integer does not contain any leading `0`'s.

Increment the large integer by one and return *the resulting array of digits*.

 

**Example 1:**

```

**Input:** digits = [1,2,3]
**Output:** [1,2,4]
**Explanation:** The array represents the integer 123.
Incrementing by one gives 123 + 1 = 124.
Thus, the result should be [1,2,4].

```

**Example 2:**

```

**Input:** digits = [4,3,2,1]
**Output:** [4,3,2,2]
**Explanation:** The array represents the integer 4321.
Incrementing by one gives 4321 + 1 = 4322.
Thus, the result should be [4,3,2,2].

```

**Example 3:**

```

**Input:** digits = [9]
**Output:** [1,0]
**Explanation:** The array represents the integer 9.
Incrementing by one gives 9 + 1 = 10.
Thus, the result should be [1,0].

```

 

**Constraints:**

- `1 <= digits.length <= 100`

- `0 <= digits[i] <= 9`

- `digits` does not contain any leading `0`'s.

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-19 09:59 UTC | ✅ Accepted | C | 0 ms | 10.2 MB | [view](submissions/1787133594_Accepted_2112533665.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The solution copies the input digits, then adds one starting from the rightmost digit. The helper `valueChanger` handles carrying recursively.

1. `plusOne` allocates a new array and copies every input digit into it, so the original input is not modified.
2. It sets `*returnSize` to the original length and calls `valueChanger`.
3. If the last digit is `9`, the helper changes it to `0` and calls itself for the digit to its left. This is the carry moving left.
4. If a digit is not `9`, it increments that digit and returns; no more carry is needed.
5. If recursion reaches `size == 0`, every original digit was `9`. It expands the array with `realloc`, shifts the zeros one place right, puts `1` at the front, and increases the returned size.

**Example:** `[1, 2, 9]` becomes `[1, 3, 0]`; `[9, 9]` becomes `[1, 0, 0]`.

**Complexity:** O(n) time and O(n) extra space for the copied result; recursion depth is O(n) in the all-nines case.

**Code note:** The code does not check whether `malloc` or `realloc` failed.

<!-- LC-SYNC:EXPLANATION:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The solution copies the input digits, then adds one from right to left. `plusOne` allocates a new array and copies the input, preserving the original. It sets `*returnSize` and calls `valueChanger`.

If the last digit is 9, `valueChanger` changes it to 0 and recursively moves to the digit on the left. If it finds a digit below 9, it increments that digit and stops carrying. If recursion reaches `size == 0`, every digit was 9: it grows the array with `realloc`, shifts the digits right, places 1 at the front, and increases the result size.

**Examples:** `[1,2,9]` becomes `[1,3,0]`; `[9,9]` becomes `[1,0,0]`.

**Complexity:** O(n) time and O(n) extra space for the copy; recursion depth is O(n) in the all-nines case.

**Code note:** Allocation failures from `malloc` and `realloc` are not checked.

<!-- LC-SYNC:EXPLANATION:END -->
