<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 19. Remove Nth Node From End of List

**Difficulty:** Medium  |  **LeetCode:** [remove-nth-node-from-end-of-list](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)
**Topics:** Linked List, Two Pointers

**Latest submission:** ✅ Accepted in Python3 — see [solution.py](solution.py)

## Problem Statement

Given the `head` of a linked list, remove the `n^th` node from the end of the list and return its head.

 

**Example 1:**

*[image omitted — view on LeetCode]*

```

**Input:** head = [1,2,3,4,5], n = 2
**Output:** [1,2,3,5]

```

**Example 2:**

```

**Input:** head = [1], n = 1
**Output:** []

```

**Example 3:**

```

**Input:** head = [1,2], n = 1
**Output:** [1]

```

 

**Constraints:**

- The number of nodes in the list is `sz`.

- `1 <= sz <= 30`

- `0 <= Node.val <= 100`

- `1 <= n <= sz`

 

**Follow up:** Could you do this in one pass?

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-12-27 07:28 UTC | ✅ Accepted | Python3 | 0 ms | 19 MB | [view](submissions/1798356492_Accepted_2225753260.py) |
| 2026-12-27 07:19 UTC | ✅ Accepted | Python | 0 ms | 12.2 MB | [view](submissions/1798355953_Accepted_2225747506.py) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

This Python solution uses recursion to reach the end of the linked list, then processes nodes while recursive calls return.

1. `loop` calls itself with `node.next` until it reaches `None`.
2. While returning, it increments global counter `i`. The last node is counted first, then the previous node, and so on.
3. When `i - 1 == n`, it skips the next node with `node.next = node.next.next`.
4. If the final count equals `n`, the removed node was the head, so `removeNthFromEnd` returns `head.next`. Otherwise it returns the original head.

**Example:** For `1 → 2 → 3 → 4 → 5` and `n = 2`, the link is changed to skip node `4`, leaving `1 → 2 → 3 → 5`.

**Complexity:** O(L) time and O(L) recursion-stack space for L nodes.

**Code note:** The counters `c` and `i` are global. This relies on resetting them before each call and is not safe for simultaneous calls.

<!-- LC-SYNC:EXPLANATION:END -->
