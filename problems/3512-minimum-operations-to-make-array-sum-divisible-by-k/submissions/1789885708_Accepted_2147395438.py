class Solution(object):
    def minOperations(self, nums, k):
        s=0
        for i in nums:
            s+=i
        return s%k

        
