<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 3894. Traffic Signal Color

**Difficulty:** Easy  |  **LeetCode:** [traffic-signal-color](https://leetcode.com/problems/traffic-signal-color/)
**Topics:** Math, String, Simulation

**Latest submission:** ✅ Accepted in Python — see [solution.py](solution.py)

## Problem Statement

You are given an integer `timer` representing the remaining time (in seconds) on a traffic signal.

The signal follows these rules:

- If `timer == 0`, the signal is `"Green"`

- If `timer == 30`, the signal is `"Orange"`

- If `30 < timer <= 90`, the signal is `"Red"`

Return the current state of the signal. If none of the above conditions are met, return `"Invalid"`.

 

**Example 1:**

**Input:** timer = 60

**Output:** "Red"

**Explanation:**

Since `timer = 60`, and `30 < timer <= 90`, the answer is `"Red"`.

**Example 2:**

**Input:** timer = 5

**Output:** "Invalid"

**Explanation:**

Since `timer = 5`, it does not satisfy any of the given conditions, the answer is `"Invalid"`.

 

**Constraints:**

- `0 <= timer <= 1000`

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-12-27 04:19 UTC | ✅ Accepted | Python | 0 ms | 12.1 MB | [view](submissions/1798345145_Accepted_2225642230.py) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:PERSONAL:START — write freely below, this section is never touched by sync -->

## Solution reference

This section is generated from recorded submissions. It describes the files and concepts available in this repository without guessing at the author's personal reasoning.

- **Accepted language:** Python
- **Solution file:** [solution.py](solution.py)
- **LeetCode topics:** Math, String, Simulation

### Review notes

- Check the constraints and edge cases in the problem statement.
- Read the linked implementation to see how the recorded solution handles the problem.
- Work out time and space complexity from the actual implementation before treating it as an optimized approach.

<!-- LC-SYNC:PERSONAL:END -->
