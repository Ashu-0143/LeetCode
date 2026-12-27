<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 13. Roman to Integer

**Difficulty:** Easy  |  **LeetCode:** [roman-to-integer](https://leetcode.com/problems/roman-to-integer/)
**Topics:** Hash Table, Math, String

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

Roman numerals are represented by seven different symbols: `I`, `V`, `X`, `L`, `C`, `D` and `M`.

```

**Symbol**       **Value**
I             1
V             5
X             10
L             50
C             100
D             500
M             1000
```

For example, `2` is written as `II` in Roman numeral, just two ones added together. `12` is written as `XII`, which is simply `X + II`. The number `27` is written as `XXVII`, which is `XX + V + II`.

Roman numerals are usually written largest to smallest from left to right. However, the numeral for four is not `IIII`. Instead, the number four is written as `IV`. Because the one is before the five we subtract it making four. The same principle applies to the number nine, which is written as `IX`. There are six instances where subtraction is used:

- `I` can be placed before `V` (5) and `X` (10) to make 4 and 9. 

- `X` can be placed before `L` (50) and `C` (100) to make 40 and 90. 

- `C` can be placed before `D` (500) and `M` (1000) to make 400 and 900.

Given a roman numeral, convert it to an integer.

 

**Example 1:**

```

**Input:** s = "III"
**Output:** 3
**Explanation:** III = 3.

```

**Example 2:**

```

**Input:** s = "LVIII"
**Output:** 58
**Explanation:** L = 50, V= 5, III = 3.

```

**Example 3:**

```

**Input:** s = "MCMXCIV"
**Output:** 1994
**Explanation:** M = 1000, CM = 900, XC = 90 and IV = 4.

```

 

**Constraints:**

- `1 <= s.length <= 15`

- `s` contains only the characters `('I', 'V', 'X', 'L', 'C', 'D', 'M')`.

- It is **guaranteed** that `s` is a valid roman numeral in the range `[1, 3999]`.

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-15 09:03 UTC | ✅ Accepted | C | 0 ms | 11.2 MB | [view](submissions/1786784582_Accepted_2107447215.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

`valueFinder` converts one Roman character to its numeric value: I=1, V=5, X=10, L=50, C=100, D=500, M=1000.

The main function scans from right to left. For each character, it compares its value with the value immediately to its right. If the right-hand value is larger, the current value is subtracted; otherwise it is added. This handles subtractive pairs such as IV (5 - 1).

**Example:** For `MCM`, it adds 1000 for M, subtracts 100 for C because the next value is 1000, then adds 1000: total 1900.

**Complexity:** O(n) time and O(1) extra space.

**Code note:** The loop first visits `s[len]`, the null terminator. `valueFinder` returns 0 for it, so it does not change the result.

<!-- LC-SYNC:EXPLANATION:END -->
