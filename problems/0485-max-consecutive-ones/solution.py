class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        c = 0
        best = 0
        for num in nums:
            if num == 1:
                c += 1
                if c > best:
                    best = c
            else:
                c = 0
        return best
