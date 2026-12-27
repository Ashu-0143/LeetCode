class Solution:
    ans = ["1"]
    for _ in range(29):
        prev = ans[-1]
        curr = []
        i = 0
        n_len = len(prev)
        while i < n_len:
            count = 1
            while i + 1 < n_len and prev[i] == prev[i + 1]:
                count += 1
                i += 1
            curr.append(str(count))
            curr.append(prev[i])
            i += 1
        ans.append("".join(curr))

    def countAndSay(self, n):

        return self.ans[n - 1]
