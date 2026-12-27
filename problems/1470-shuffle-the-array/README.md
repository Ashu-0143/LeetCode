<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 1470. Shuffle the Array

**Difficulty:** Easy  |  **LeetCode:** [shuffle-the-array](https://leetcode.com/problems/shuffle-the-array/)
**Topics:** Array

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

Given the array `nums` consisting of `2n` elements in the form `[x_1,x_2,...,x_n,y_1,y_2,...,y_n]`.


*Return the array in the form* `[x_1,y_1,x_2,y_2,...,x_n,y_n]`.


 

**Example 1:**


```

**Input:** nums = [2,5,1,3,4,7], n = 3
**Output:** [2,3,5,4,1,7] 
**Explanation:** Since x_1=2, x_2=5, x_3=1, y_1=3, y_2=4, y_3=7 then the answer is [2,3,5,4,1,7].

```




**Example 2:**


```

**Input:** nums = [1,2,3,4,4,3,2,1], n = 4
**Output:** [1,4,2,3,3,2,4,1]

```




**Example 3:**


```

**Input:** nums = [1,1,2,2], n = 2
**Output:** [1,2,1,2]

```




 

**Constraints:**



- `1 <= n <= 500`

- `nums.length == 2n`

- `1 <= nums[i] <= 10^3`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-09-03 02:06 UTC | ✅ Accepted | C | 8 ms | 12.4 MB | [view](submissions/1788401217_Accepted_2129068208.c) |
| 2026-09-03 02:06 UTC | ✅ Accepted | C | 16 ms | 12.3 MB | [view](submissions/1788401186_Accepted_2129067983.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:PERSONAL:START — write freely below, this section is never touched by sync -->

## Solution reference

This section is generated from recorded submissions. It describes the files and concepts available in this repository without guessing at the author's personal reasoning.

- **Accepted language:** C
- **Solution file:** [solution.c](solution.c)
- **LeetCode topics:** Array

### Review notes

- Check the constraints and edge cases in the problem statement.
- Read the linked implementation to see how the recorded solution handles the problem.
- Work out time and space complexity from the actual implementation before treating it as an optimized approach.

<!-- LC-SYNC:PERSONAL:END -->
