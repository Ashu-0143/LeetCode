class Solution(object):
    def minOperations(self, nums, k):
        s=1
        for i in nums:
            s+=i
        return (s-1)%k

        
