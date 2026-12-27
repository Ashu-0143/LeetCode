<!-- LC-SYNC:AUTO-GENERATED:START — do not edit below, it is overwritten on every sync -->

# 195. Tenth Line

**Difficulty:** Easy  |  **LeetCode:** [tenth-line](https://leetcode.com/problems/tenth-line/)
**Topics:** Shell

**Latest submission:** ✅ Accepted in Bash — see [solution.sh](solution.sh)

## Problem Statement

Given a text file `file.txt`, print just the 10th line of the file.


**Example:**


Assume that `file.txt` has the following content:


```

Line 1
Line 2
Line 3
Line 4
Line 5
Line 6
Line 7
Line 8
Line 9
Line 10

```




Your script should output the tenth line, which is:


```

Line 10

```



**Note:**

1. If the file contains less than 10 lines, what should you output?

2. There's at least three different solutions. Try to explore all possibilities.

## Submission History

| Date | Status | Language | Runtime | Memory | Code |
| --- | --- | --- | --- | --- | --- |
| 2026-09-20 06:30 UTC | ✅ Accepted | Bash | 20 ms | 4 MB | [view](submissions/1789885820_Accepted_2147397132.sh) |
| 2026-09-20 06:30 UTC | ✅ Accepted | Bash | 17 ms | 3.9 MB | [view](submissions/1789885809_Accepted_2147396951.sh) |
| 2026-09-20 06:29 UTC | ✅ Accepted | Bash | 23 ms | 3.8 MB | [view](submissions/1789885795_Accepted_2147396762.sh) |
| 2026-09-20 06:29 UTC | ✅ Accepted | Bash | 21 ms | 3.9 MB | [view](submissions/1789885791_Accepted_2147396696.sh) |
| 2026-08-26 09:42 UTC | ✅ Accepted | Bash | 23 ms | 3.9 MB | [view](submissions/1787737377_Accepted_2120635472.sh) |
| 2026-08-26 09:42 UTC | ❌ Wrong Answer | Bash | N/A | N/A | [view](submissions/1787737367_Wrong-Answer_2120635303.sh) |
| 2026-08-26 09:42 UTC | ✅ Accepted | Bash | 18 ms | 4 MB | [view](submissions/1787737355_Accepted_2120635127.sh) |
| 2026-08-26 09:41 UTC | 💥 Runtime Error | Bash | N/A | N/A | [view](submissions/1787737263_Runtime-Error_2120633780.sh) |

<!-- LC-SYNC:AUTO-GENERATED:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

This solution uses the Unix `sed` command to print one specific line from a text file.

- `sed` reads and processes the input file.
- `10p` means “print line 10”.
- `file.txt` is the input filename.

So the command prints only the tenth line of `file.txt`.

**Complexity:** O(n) input scanning in the general case, where n is the number of lines read; the command does not load the whole file into a shell variable.

**Code note:** The command expects a file named `file.txt` in the working directory, as provided by the LeetCode shell environment.

<!-- LC-SYNC:EXPLANATION:END -->

<!-- LC-SYNC:EXPLANATION:START -->

## How the solution works

This solution uses Unix `sed` to print one line from a text file. `10p` means “print line 10”, and `file.txt` is the input filename. The command therefore outputs only the tenth line.

**Complexity:** O(n) input scanning in the general case, where n is the number of lines read.

**Code note:** It expects `file.txt` in the current working directory, as provided by the LeetCode shell environment.

<!-- LC-SYNC:EXPLANATION:END -->
