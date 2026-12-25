<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 319. Bulb Switcher

**Difficulty:** Medium  |  **LeetCode:** [bulb-switcher](https://leetcode.com/problems/bulb-switcher/)
**Topics:** Math, Brainteaser

**Latest submission:** ✅ Accepted in Python — see [`solution.py`](solution.py)

## Problem Statement

There are `n` bulbs that are initially off. You first turn on all the bulbs, then you turn off every second bulb.

On the third round, you toggle every third bulb (turning on if it's off or turning off if it's on). For the `i^th` round, you toggle every `i` bulb. For the `n^th` round, you only toggle the last bulb.

Return *the number of bulbs that are on after `n` rounds*.

 

**Example 1:**

*[image omitted — view on LeetCode]*

```

**Input:** n = 3
**Output:** 1
**Explanation:** At first, the three bulbs are [off, off, off].
After the first round, the three bulbs are [on, on, on].
After the second round, the three bulbs are [on, off, on].
After the third round, the three bulbs are [on, off, off].
So you should return 1 because there is only one bulb is on.
```

**Example 2:**

```

**Input:** n = 0
**Output:** 0

```

**Example 3:**

```

**Input:** n = 1
**Output:** 1

```

 

**Constraints:**

- `0 <= n <= 10^9`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-12-24 15:36 UTC | ✅ Accepted | Python | 1 ms | 12.2 MB | [view](submissions/1798126581_Accepted_2224077458.py) |
| 2026-12-24 15:00 UTC | ⏱️ Time Limit Exceeded | Python | N/A | N/A | [view](submissions/1798124430_Time-Limit-Exceeded_2224056837.py) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:PERSONAL:START — write freely below, this section is never touched by sync -->

### My Approach

_How I personally solved it — write this yourself._

### Complexity

- Time complexity:
- Space complexity:

### My Notes

_Mistakes made, edge cases missed, anything worth remembering._

### What I Learned

_Anything useful for next time._

<!-- LC-SYNC:PERSONAL:END -->
