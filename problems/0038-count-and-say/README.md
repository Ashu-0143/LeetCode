<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 38. Count and Say

**Difficulty:** Medium  |  **LeetCode:** [count-and-say](https://leetcode.com/problems/count-and-say/)
**Topics:** String

**Latest submission:** ✅ Accepted in Python3 — see [solution.py](solution.py)

## Problem Statement

The **count-and-say** sequence is a sequence of digit strings defined by the recursive formula:

- `countAndSay(1) = "1"`

- `countAndSay(n)` is the run-length encoding of `countAndSay(n - 1)`.

Run-length encoding (RLE) is a string compression method that works by replacing each maximal group of consecutive identical characters with the concatenation of the length of the group followed by the character itself. For example, to compress the string `"3322251"` we replace `"33"` with `"23"`, replace `"222"` with `"32"`, replace `"5"` with `"15"`, and replace `"1"` with `"11"`. Thus the compressed string becomes `"23321511"`.

Given a positive integer `n`, return *the *`n^th`* element of the **count-and-say** sequence*.

 

**Example 1:**

**Input:** n = 4

**Output:** "1211"

**Explanation:**

```

countAndSay(1) = "1"
countAndSay(2) = RLE of "1" = "11"
countAndSay(3) = RLE of "11" = "21"
countAndSay(4) = RLE of "21" = "1211"

```

**Example 2:**

**Input:** n = 1

**Output:** "1"

**Explanation:**

This is the base case.

 

**Constraints:**

- `1 <= n <= 30`

 
**Follow up:** Could you solve it iteratively?

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-12-27 04:13 UTC | ✅ Accepted | Python3 | 0 ms | 19.1 MB | [view](submissions/1798344813_Accepted_2225639655.py) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The class builds the first 30 Count-and-Say strings once.

1. `ans` starts with `"1"`, the first term.
2. For each next term, `prev` is the previous string and `curr` stores the new one.
3. The inner loop counts consecutive identical characters using `count`.
4. It appends the count as text, followed by the repeated character. For example, `"111"` becomes `"31"` (three 1s).
5. It joins `curr` into a string and appends it to `ans`.
6. `countAndSay(n)` returns `ans[n - 1]` because list indexes start at zero.

**Example:** The sequence begins `1`, `11`, `21`, `1211`, `111221`.

**Complexity:** Work is proportional to the combined lengths of the generated terms. After initialization, retrieving a term is O(1).

**Code note:** The generation loop is in the class body, so it runs when Python defines the class, not on every method call.

<!-- LC-SYNC:EXPLANATION:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The class builds the first 30 Count-and-Say strings once. `ans` starts with `"1"`. For each next term, the code scans the previous string, counts each run of identical adjacent characters, and appends the count followed by that character. For example, `"111"` becomes `"31"` (three 1s). The joined result is appended to `ans`. `countAndSay(n)` returns `ans[n - 1]` because Python indexes start at zero.

**Example:** The sequence begins `1`, `11`, `21`, `1211`, `111221`.

**Complexity:** Work is proportional to the combined lengths of the generated terms. Retrieving a precomputed term is O(1).

**Code note:** The generation loop is in the class body, so it runs when Python defines the class.

<!-- LC-SYNC:EXPLANATION:END -->
