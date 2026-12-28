class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        if len(nums)==1:
            return sum(nums)
        start=nums[0]
        count=m=1
        for i in nums[1:]:
            if start==i and i==1:
                count+=1
                if m<count:
                    m=count
            else:
                start=i
                count=1
        
        return m
