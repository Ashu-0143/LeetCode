class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        start=nums[0]
        count=1
        maximum=1
        for i in range(len(nums[1:])):
            if start == nums[i]:
                count+=1
            else:
                if maximum<count:
                    maximum=count
                start=nums[i]
                count=1
        return maximum

        
