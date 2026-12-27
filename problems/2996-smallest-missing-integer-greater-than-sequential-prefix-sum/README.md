<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 2996. Smallest Missing Integer Greater Than Sequential Prefix Sum

**Difficulty:** Easy  |  **LeetCode:** [smallest-missing-integer-greater-than-sequential-prefix-sum](https://leetcode.com/problems/smallest-missing-integer-greater-than-sequential-prefix-sum/)
**Topics:** Array, Hash Table, Sorting

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

You are given a **0-indexed** array of integers `nums`.

A prefix `nums[0..i]` is **sequential** if, for all `1 <= j <= i`, `nums[j] = nums[j - 1] + 1`. In particular, the prefix consisting only of `nums[0]` is **sequential**.

Return *the **smallest** integer* `x` *missing from* `nums` *such that* `x` *is greater than or equal to the sum of the **longest** sequential prefix.*

 

**Example 1:**

```

**Input:** nums = [1,2,3,2,5]
**Output:** 6
**Explanation:** The longest sequential prefix of nums is [1,2,3] with a sum of 6. 6 is not in the array, therefore 6 is the smallest missing integer greater than or equal to the sum of the longest sequential prefix.

```

**Example 2:**

```

**Input:** nums = [3,4,5,1,12,14,13]
**Output:** 15
**Explanation:** The longest sequential prefix of nums is [3,4,5] with a sum of 12. 12, 13, and 14 belong to the array while 15 does not. Therefore 15 is the smallest missing integer greater than or equal to the sum of the longest sequential prefix.

```

 

**Constraints:**

- `1 <= nums.length <= 50`

- `1 <= nums[i] <= 50`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-28 10:15 UTC | ✅ Accepted | C | 0 ms | 10.6 MB | [view](submissions/1787912138_Accepted_2122774846.c) |
| 2026-08-28 10:15 UTC | ✅ Accepted | C | 2 ms | 10.6 MB | [view](submissions/1787912110_Accepted_2122774507.c) |
| 2026-08-28 10:09 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787911774_Wrong-Answer_2122770394.c) |
| 2026-08-28 10:06 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787911591_Wrong-Answer_2122768098.c) |
| 2026-08-28 10:04 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787911453_Wrong-Answer_2122766322.c) |
| 2026-08-28 07:29 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787902151_Wrong-Answer_2122660736.c) |
| 2026-08-28 07:26 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787901961_Wrong-Answer_2122658642.c) |
| 2026-08-28 07:23 UTC | 💥 Runtime Error | C | N/A | N/A | [view](submissions/1787901819_Runtime-Error_2122657068.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function first finds the sum of the longest consecutive-increasing prefix, then searches upward for the smallest integer greater than that sum that does not appear in the array.

1. It initializes `sum` with the first element.
2. It builds `arr`, a lookup table where `arr[value] = 1` means that value appears in `nums`. At the same time, `max` becomes the sum of all array values.
3. It scans adjacent values. If the next value is exactly one greater than the previous value, it adds it to the sequential-prefix sum.
4. At the first break in the sequence, it checks whether `sum` is already present. If it is, it increases the candidate until it finds a value whose lookup entry is zero.
5. That first absent value is returned.

**Example:** For a prefix `1, 2, 3`, the prefix sum is 6. The search starts at 6 and returns the first value above 6 that is not in the input.

**Complexity:** O(n + r) time and O(r) space, where r is the candidate-value range searched in the lookup array.

**Code note:** The fixed `arr[2500]` requires every input value to be a valid index in that range. The code relies on the problem constraints for that assumption.

<!-- LC-SYNC:EXPLANATION:END -->
