<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 3512. Minimum Operations to Make Array Sum Divisible by K

**Difficulty:** Easy  |  **LeetCode:** [minimum-operations-to-make-array-sum-divisible-by-k](https://leetcode.com/problems/minimum-operations-to-make-array-sum-divisible-by-k/)
**Topics:** Array, Math

**Latest submission:** ✅ Accepted in Python — see [solution.py](solution.py)

## Problem Statement

You are given an integer array `nums` and an integer `k`. You can perform the following operation any number of times:

- Select an index `i` and replace `nums[i]` with `nums[i] - 1`.

Return the **minimum** number of operations required to make the sum of the array divisible by `k`.

 

**Example 1:**

**Input:** nums = [3,9,7], k = 5

**Output:** 4

**Explanation:**

- Perform 4 operations on `nums[1] = 9`. Now, `nums = [3, 5, 7]`.

- The sum is 15, which is divisible by 5.

**Example 2:**

**Input:** nums = [4,1,3], k = 4

**Output:** 0

**Explanation:**

- The sum is 8, which is already divisible by 4. Hence, no operations are needed.

**Example 3:**

**Input:** nums = [3,2], k = 6

**Output:** 5

**Explanation:**

- Perform 3 operations on `nums[0] = 3` and 2 operations on `nums[1] = 2`. Now, `nums = [0, 0]`.

- The sum is 0, which is divisible by 6.

 

**Constraints:**

- `1 <= nums.length <= 1000`

- `1 <= nums[i] <= 1000`

- `1 <= k <= 100`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-09-20 06:28 UTC | ✅ Accepted | Python | 4 ms | 12.5 MB | [view](submissions/1789885708_Accepted_2147395438.py) |
| 2026-09-20 06:28 UTC | ✅ Accepted | Python | 5 ms | 12.6 MB | [view](submissions/1789885698_Accepted_2147395265.py) |
| 2026-09-20 06:28 UTC | ✅ Accepted | Python | 2 ms | 12.6 MB | [view](submissions/1789885687_Accepted_2147395099.py) |
| 2026-09-20 06:27 UTC | ✅ Accepted | Python | 13 ms | 12.7 MB | [view](submissions/1789885661_Accepted_2147394719.py) |
| 2026-09-20 06:26 UTC | ✅ Accepted | Python | 9 ms | 12.5 MB | [view](submissions/1789885608_Accepted_2147393888.py) |
| 2026-09-20 06:26 UTC | ✅ Accepted | Python | 0 ms | 12.4 MB | [view](submissions/1789885595_Accepted_2147393703.py) |
| 2026-09-20 06:23 UTC | ✅ Accepted | Python | 0 ms | 12.5 MB | [view](submissions/1789885395_Accepted_2147390600.py) |
| 2026-09-20 06:23 UTC | ✅ Accepted | Python | 1 ms | 12.6 MB | [view](submissions/1789885381_Accepted_2147390380.py) |
| 2026-09-20 06:22 UTC | ✅ Accepted | Python | 0 ms | 12.7 MB | [view](submissions/1789885357_Accepted_2147390000.py) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function adds every number in `nums` to get the total sum `s`, then returns `s % k`.

The idea is that one allowed operation reduces the total sum by 1. The remainder tells how many reductions are needed to reach the nearest lower multiple of `k`. For example, if the sum is 17 and `k` is 5, the remainder is 2, so two operations reduce the sum to 15.

**Complexity:** O(n) time for the single pass through the array and O(1) extra space.

**Code note:** The implementation assumes `k` is positive, as specified by the problem.

<!-- LC-SYNC:EXPLANATION:END -->
