<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 141. Linked List Cycle

**Difficulty:** Easy  |  **LeetCode:** [linked-list-cycle](https://leetcode.com/problems/linked-list-cycle/)
**Topics:** Hash Table, Linked List, Two Pointers, Floyd's Cycle Finding Algorithm

**Latest submission:** ✅ Accepted in C — see [solution.c](solution.c)

## Problem Statement

Given `head`, the head of a linked list, determine if the linked list has a cycle in it.

There is a cycle in a linked list if there is some node in the list that can be reached again by continuously following the `next` pointer. Internally, `pos` is used to denote the index of the node that tail's `next` pointer is connected to. **Note that `pos` is not passed as a parameter**.

Return `true`* if there is a cycle in the linked list*. Otherwise, return `false`.

 

**Example 1:**

*[image omitted — view on LeetCode]*

```

**Input:** head = [3,2,0,-4], pos = 1
**Output:** true
**Explanation:** There is a cycle in the linked list, where the tail connects to the 1st node (0-indexed).

```

**Example 2:**

*[image omitted — view on LeetCode]*

```

**Input:** head = [1,2], pos = 0
**Output:** true
**Explanation:** There is a cycle in the linked list, where the tail connects to the 0th node.

```

**Example 3:**

*[image omitted — view on LeetCode]*

```

**Input:** head = [1], pos = -1
**Output:** false
**Explanation:** There is no cycle in the linked list.

```

 

**Constraints:**

- The number of the nodes in the list is in the range `[0, 10^4]`.

- `-10^5 <= Node.val <= 10^5`

- `pos` is `-1` or a **valid index** in the linked-list.

 

**Follow up:** Can you solve it using `O(1)` (i.e. constant) memory?

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-08-26 10:31 UTC | ✅ Accepted | C | 14 ms | 12 MB | [view](submissions/1787740298_Accepted_2120679018.c) |
| 2026-08-26 10:16 UTC | ❌ Wrong Answer | C | N/A | N/A | [view](submissions/1787739378_Wrong-Answer_2120665591.c) |
| 2026-08-26 10:00 UTC | ⏱️ Time Limit Exceeded | C | N/A | N/A | [view](submissions/1787738439_Time-Limit-Exceeded_2120651176.c) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

This function uses Floyd's slow-and-fast pointer method to detect whether a linked list loops back to an earlier node.

1. If `head` is `NULL`, the list is empty, so it cannot contain a cycle.
2. Both `slow` and `fast` start at the head.
3. Before moving, the code checks whether the required next pointers exist. If the fast pointer cannot safely move two nodes, the list has reached its end and there is no cycle.
4. `slow` moves one node; `fast` moves two nodes.
5. If they point to the same node, the fast pointer has caught the slow pointer inside a cycle, so the function returns true.
6. If the loop ends, it returns false.

**Example:** In `1 → 2 → 3 → 2 ...`, the fast pointer eventually meets the slow pointer, showing that the list loops.

**Complexity:** O(n) time and O(1) extra space.

<!-- LC-SYNC:EXPLANATION:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

This function uses Floyd's slow-and-fast pointer method. Both pointers start at `head`. On each iteration, `slow` moves one node and `fast` moves two. Before moving, the code checks whether the fast pointer has enough next links to move safely. If it cannot move two steps, the list ends and there is no cycle. If `slow == fast`, the fast pointer has caught the slow pointer inside a loop, so the function returns true.

**Example:** In `1 → 2 → 3 → 2 ...`, the pointers eventually meet, proving that a cycle exists.

**Complexity:** O(n) time and O(1) extra space.

<!-- LC-SYNC:EXPLANATION:END -->
