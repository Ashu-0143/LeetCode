<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 21. Merge Two Sorted Lists

**Difficulty:** Easy  |  **LeetCode:** [merge-two-sorted-lists](https://leetcode.com/problems/merge-two-sorted-lists/)
**Topics:** Linked List, Recursion

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

You are given the heads of two sorted linked lists `list1` and `list2`.

Merge the two lists into one **sorted** list. The list should be made by splicing together the nodes of the first two lists.

Return *the head of the merged linked list*.

 

**Example 1:**

*[image omitted — view on LeetCode]*

```

**Input:** list1 = [1,2,4], list2 = [1,3,4]
**Output:** [1,1,2,3,4,4]

```

**Example 2:**

```

**Input:** list1 = [], list2 = []
**Output:** []

```

**Example 3:**

```

**Input:** list1 = [], list2 = [0]
**Output:** [0]

```

 

**Constraints:**

- The number of nodes in both lists is in the range `[0, 50]`.

- `-100 <= Node.val <= 100`

- Both `list1` and `list2` are sorted in **non-decreasing** order.

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-22 14:42 UTC | ✅ Accepted | C | 205 ms | 11.5 MB | [view](submissions/1787409722_Accepted_2116252757.c) |
| 2026-08-22 11:54 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787399684_Wrong-Answer_2116090498.c) |
| 2026-08-22 11:54 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787399675_Wrong-Answer_2116090376.c) |
| 2026-08-22 10:49 UTC | 🛠️ Compile Error | C | N/A | N/A | [view](submissions/1787395752_Compile-Error_2116033164.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:PERSONAL:START — write freely below, this section is never touched by sync -->

## Solution reference

This section is generated from recorded submissions. It describes the files and concepts available in this repository without guessing at the author's personal reasoning.

- **Accepted language:** C
- **Solution file:** [solution.c](solution.c)
- **LeetCode topics:** Linked List, Recursion

### Review notes

- Check the constraints and edge cases in the problem statement.
- Read the linked implementation to see how the recorded solution handles the problem.
- Work out time and space complexity from the actual implementation before treating it as an optimized approach.

<!-- LC-SYNC:PERSONAL:END -->
