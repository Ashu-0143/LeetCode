<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 3658. GCD of Odd and Even Sums

**Difficulty:** Easy  |  **LeetCode:** [gcd-of-odd-and-even-sums](https://leetcode.com/problems/gcd-of-odd-and-even-sums/)
**Topics:** Math, Number Theory

**Latest submission:** ✅ Accepted in Python — see [solution.py](solution.py)

## Problem Statement

You are given an integer `n`. Your task is to compute the **GCD** (greatest common divisor) of two values:

-

`sumOdd`: the sum of the smallest `n` positive odd numbers.

-

`sumEven`: the sum of the smallest `n` positive even numbers.

Return the GCD of `sumOdd` and `sumEven`.

 

**Example 1:**

**Input:** n = 4

**Output:** 4

**Explanation:**

- Sum of the first 4 odd numbers `sumOdd = 1 + 3 + 5 + 7 = 16`

- Sum of the first 4 even numbers `sumEven = 2 + 4 + 6 + 8 = 20`

Hence, `GCD(sumOdd, sumEven) = GCD(16, 20) = 4`.

**Example 2:**

**Input:** n = 5

**Output:** 5

**Explanation:**

- Sum of the first 5 odd numbers `sumOdd = 1 + 3 + 5 + 7 + 9 = 25`

- Sum of the first 5 even numbers `sumEven = 2 + 4 + 6 + 8 + 10 = 30`

Hence, `GCD(sumOdd, sumEven) = GCD(25, 30) = 5`.

 

**Constraints:**

- `1 <= n <= 10​​​​​​​00`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-09-20 06:06 UTC | ✅ Accepted | Python | 0 ms | 12.4 MB | [view](submissions/1789884369_Accepted_2147375038.py) |
| 2026-09-18 14:24 UTC | ✅ Accepted | C | 0 ms | 9.2 MB | [view](submissions/1789741477_Accepted_2145816224.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

This problem folder contains a Python and a C implementation.

**Python (`solution.py`):** The method returns `n` directly. This uses the mathematical result that the sum of the first n odd numbers is `n²`, and the sum of the first n even numbers is `n(n + 1)`. Their greatest common divisor is `n`.

**C (`solution.c`):** The code builds the odd-number sum by adding `1, 3, 5, ...` for n iterations. It then adds n to that sum to form the even-number sum. `maxi` stores the larger and smaller values in global variables, and `gcd` is intended to apply Euclid's algorithm using remainders.

**Important C code issue:** `gcd` recursively calculates `val = gcd(second, remainder)` but then returns `remainder` instead of `val`. When the remainder is zero, it also returns zero. Therefore this C implementation does not correctly return the GCD. The Python implementation returns the expected mathematical result.

**Complexity:** Python version is O(1) time and O(1) space. The C sum-building loop is O(n), with the intended Euclidean GCD step O(log n).

<!-- LC-SYNC:EXPLANATION:END -->
