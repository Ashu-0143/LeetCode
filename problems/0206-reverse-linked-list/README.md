<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 206. Reverse Linked List

**Difficulty:** Easy  |  **LeetCode:** [reverse-linked-list](https://leetcode.com/problems/reverse-linked-list/)
**Topics:** Linked List, Recursion

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

Given the `head` of a singly linked list, reverse the list, and return *the reversed list*.

 

**Example 1:**

*[image omitted — view on LeetCode]*

```

**Input:** head = [1,2,3,4,5]
**Output:** [5,4,3,2,1]

```

**Example 2:**

*[image omitted — view on LeetCode]*

```

**Input:** head = [1,2]
**Output:** [2,1]

```

**Example 3:**

```

**Input:** head = []
**Output:** []

```

 

**Constraints:**

- The number of nodes in the list is the range `[0, 5000]`.

- `-5000 <= Node.val <= 5000`

 

**Follow up:** A linked list can be reversed either iteratively or recursively. Could you implement both?

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-09-16 16:33 UTC | ✅ Accepted | C | 0 ms | 11.5 MB | [view](submissions/1789576395_Accepted_2143872814.c) |
| 2026-09-16 16:32 UTC | 💥 Runtime Error | C | N/A | N/A | [view](submissions/1789576332_Runtime-Error_2143871613.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

This C solution reverses a singly linked list recursively. The global pointer `temp2` remembers the original tail, which becomes the new head.

1. `reverseList` handles an empty list or a one-node list immediately.
2. Otherwise it calls `reverse(head, head->next)`.
3. `reverse` keeps calling itself with the next node until `temp` reaches the original tail.
4. At the tail, it stores that node in `temp2`.
5. As recursion unwinds, each node changes its `next` pointer to point to the node before it (`temp->next = head`). This reverses the links one by one.
6. Back in `reverseList`, `temp3->next = NULL` removes the old forward link from the original head, making it the new tail.
7. It returns `temp2`, the original tail and new head.

**Example:** `1 → 2 → 3 → NULL` becomes `3 → 2 → 1 → NULL`.

**Complexity:** O(n) time and O(n) recursion-stack space.

**Code note:** `temp2` is global, so the function is not reentrant or safe for concurrent calls.

<!-- LC-SYNC:EXPLANATION:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

This C solution reverses a singly linked list recursively. The global pointer `temp2` remembers the original tail, which becomes the new head.

1. `reverseList` immediately returns if the list is empty or has one node.
2. Otherwise it calls `reverse(head, head->next)`.
3. `reverse` calls itself with the next node until it reaches the original tail.
4. At the tail, it stores that node in `temp2`.
5. As recursive calls return, each node changes its `next` pointer to point to the node before it (`temp->next = head`).
6. `reverseList` then sets the original head's `next` to `NULL`, making it the new tail, and returns `temp2` as the new head.

**Example:** `1 → 2 → 3 → NULL` becomes `3 → 2 → 1 → NULL`.

**Complexity:** O(n) time and O(n) recursion-stack space.

**Code note:** `temp2` is global, so the function is not reentrant or safe for concurrent calls.

<!-- LC-SYNC:EXPLANATION:END -->
