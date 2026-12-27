<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 26. Remove Duplicates from Sorted Array

**Difficulty:** Easy  |  **LeetCode:** [remove-duplicates-from-sorted-array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)
**Topics:** Array, Two Pointers

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

Given an integer array `nums` sorted in **non-decreasing order**, remove the duplicates **in-place** such that each unique element appears only **once**. The **relative order** of the elements should be kept the **same**.

Consider the number of *unique elements* in `nums` to be `k**​​​​​​​**`​​​​​​​. After removing duplicates, return the number of unique elements `k`.

The first `k` elements of `nums` should contain the unique numbers in **sorted order**. The remaining elements beyond index `k - 1` can be ignored.

**Custom Judge:**

The judge will test your solution with the following code:

```

int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}

```

If all assertions pass, then your solution will be **accepted**.

 

**Example 1:**

```

**Input:** nums = [1,1,2]
**Output:** 2, nums = [1,2,_]
**Explanation:** Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).

```

**Example 2:**

```

**Input:** nums = [0,0,1,1,1,2,2,3,3,4]
**Output:** 5, nums = [0,1,2,3,4,_,_,_,_,_]
**Explanation:** Your function should return k = 5, with the first five elements of nums being 0, 1, 2, 3, and 4 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).

```

 

**Constraints:**

- `1 <= nums.length <= 3 * 10^4`

- `-100 <= nums[i] <= 100`

- `nums` is sorted in **non-decreasing** order.

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-09-03 02:32 UTC | ✅ Accepted | C | 0 ms | 12.9 MB | [view](submissions/1788402742_Accepted_2129080253.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

Because the input is sorted, duplicate values are adjacent. The solution uses two indexes.

1. `j` marks the position of the last unique value kept at the front. It starts at index 0.
2. `i` scans the remaining array.
3. If `nums[i]` is greater than `nums[j]`, it is a new value. The code advances `j` and copies that value into `nums[j]`.
4. If the values are equal, it skips the duplicate.
5. It returns `j + 1`, the count of unique values stored at the beginning.

**Example:** `[1, 1, 2, 2, 3]` becomes `[1, 2, 3, 2, 3]` in memory, and the function returns `3`. Only the first three positions are part of the result.

**Complexity:** O(n) time and O(1) extra space.

**Code note:** The problem constraints guarantee at least one element.

<!-- LC-SYNC:EXPLANATION:END -->
