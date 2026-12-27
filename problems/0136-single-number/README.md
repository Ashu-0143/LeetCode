<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 136. Single Number

**Difficulty:** Easy  |  **LeetCode:** [single-number](https://leetcode.com/problems/single-number/)
**Topics:** Array, Bit Manipulation

**Latest submission:** ✅ Accepted in Python — see [solution.py](solution.py)

## Problem Statement

Given a **non-empty** array of integers `nums`, every element appears *twice* except for one. Find that single one.

You must implement a solution with a linear runtime complexity and use only constant extra space.

 

**Example 1:**

**Input:** nums = [2,2,1]

**Output:** 1

**Example 2:**

**Input:** nums = [4,1,2,1,2]

**Output:** 4

**Example 3:**

**Input:** nums = [1]

**Output:** 1

 

**Constraints:**

- `1 <= nums.length <= 3 * 10^4`

- `-3 * 10^4 <= nums[i] <= 3 * 10^4`

- Each element in the array appears twice except for one element which appears only once.

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-15 05:17 UTC | ✅ Accepted | Python | 6883 ms | 13.9 MB | [view](submissions/1786771073_Accepted_2107239806.py) |
| 2026-08-14 06:27 UTC | ✅ Accepted | Python | 6935 ms | 14.1 MB | [view](submissions/1786688876_Accepted_2106264835.py) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The Python expression builds a string containing only values that occur exactly once, then converts that string to an integer.

1. The list comprehension visits every value `i` in `nums`.
2. `nums.count(i)` counts how many times that value appears in the whole list.
3. If the count is 1, `str(i)` is included; otherwise an empty string is included.
4. `''.join(...)` combines the selected text, and `int(...)` converts it back to a number.

**Example:** For `[2, 2, 5]`, both `2`s are omitted and `5` is included, so the result is `5`.

**Complexity:** O(n²) time because `count` scans the list for each element; O(n) extra space for the intermediate strings.

**Code note:** This relies on the problem guarantee that exactly one value occurs once and all others occur twice. A bitwise XOR solution is more efficient (O(n) time and O(1) extra space).

<!-- LC-SYNC:EXPLANATION:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The Python expression keeps values that occur exactly once. For each `i`, `nums.count(i)` scans the list. If the count is 1, the list comprehension includes `str(i)`; otherwise it includes an empty string. `join` combines the selected text, and `int` converts it back to a number.

**Example:** `[2,2,5]` omits both 2s and includes 5, returning `5`.

**Complexity:** O(n²) time because `count` scans the list for every item; O(n) extra space for intermediate strings.

**Code note:** This relies on the problem guarantee that exactly one value occurs once and all others occur twice. XOR would solve it in O(n) time and O(1) extra space.

<!-- LC-SYNC:EXPLANATION:END -->
