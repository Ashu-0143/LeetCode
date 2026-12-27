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

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

This implementation inserts values from `list2` into the sorted `list1`, one at a time.

**Helper `append(lst2, lst1)`:** It creates a new node containing `lst2->val`. If the value is smaller than the first node, it inserts it before the head. Otherwise it walks through `list1` with `prev` and `head`, looking for neighboring values where `prev->val <= newNode->val <= head->val`. It inserts between them, or attaches the node at the tail if it reaches the end.

**Main function:** It handles either list being empty, then visits each node in `list2`, calls `append` to insert that value into `list1`, and returns the updated head.

**Complexity:** Worst-case O(m × (n + m)) time for list lengths n and m, because each insertion can scan the growing first list. It allocates a new node for each value from the second list.

**Code note:** This is a learning implementation. It prints debugging messages, allocates some unused nodes, and copies values into new nodes rather than reusing the original nodes.

<!-- LC-SYNC:EXPLANATION:END -->
