<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 1431. Kids With the Greatest Number of Candies

**Difficulty:** Easy  |  **LeetCode:** [kids-with-the-greatest-number-of-candies](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/)
**Topics:** Array

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

There are `n` kids with candies. You are given an integer array `candies`, where each `candies[i]` represents the number of candies the `i^th` kid has, and an integer `extraCandies`, denoting the number of extra candies that you have.

Return *a boolean array *`result`* of length *`n`*, where *`result[i]`* is *`true`* if, after giving the *`i^th`* kid all the *`extraCandies`*, they will have the **greatest** number of candies among all the kids**, or *`false`* otherwise*.

Note that **multiple** kids can have the **greatest** number of candies.

 

**Example 1:**

```

**Input:** candies = [2,3,5,1,3], extraCandies = 3
**Output:** [true,true,true,false,true]
**Explanation:** If you give all extraCandies to:
- Kid 1, they will have 2 + 3 = 5 candies, which is the greatest among the kids.
- Kid 2, they will have 3 + 3 = 6 candies, which is the greatest among the kids.
- Kid 3, they will have 5 + 3 = 8 candies, which is the greatest among the kids.
- Kid 4, they will have 1 + 3 = 4 candies, which is not the greatest among the kids.
- Kid 5, they will have 3 + 3 = 6 candies, which is the greatest among the kids.

```

**Example 2:**

```

**Input:** candies = [4,2,1,1,2], extraCandies = 1
**Output:** [true,false,false,false,false]
**Explanation:** There is only 1 extra candy.
Kid 1 will always have the greatest number of candies, even if a different kid is given the extra candy.

```

**Example 3:**

```

**Input:** candies = [12,1,12], extraCandies = 10
**Output:** [true,false,true]

```

 

**Constraints:**

- `n == candies.length`

- `2 <= n <= 100`

- `1 <= candies[i] <= 100`

- `1 <= extraCandies <= 50`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-19 11:43 UTC | ✅ Accepted | C | 0 ms | 10.5 MB | [view](submissions/1787139785_Accepted_2112631777.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

The function returns a boolean array showing which children could have the greatest number of candies after receiving all the extra candies.

1. It allocates a boolean result array with one entry per child.
2. The first loop finds the current maximum candy count and stores it in `high`.
3. The second loop calculates `candies[i] + extraCandies` for each child.
4. If that value is at least `high`, it stores `true`; otherwise it stores `false`.
5. It sets `*returnSize` to the number of children and returns the result array.

**Example:** If the current maximum is 5 and a child has 3 candies with 2 extra, that child can reach 5, so the corresponding result is true.

**Complexity:** O(n) time for the two passes and O(n) space for the returned boolean array.

**Code note:** `high` starts at zero, which is suitable for the non-negative candy counts in the problem.

<!-- LC-SYNC:EXPLANATION:END -->
