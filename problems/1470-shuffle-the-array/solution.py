class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        a=len(nums)//2
        arr=[]
        for i in range(a):
            arr.append(nums[i])
            arr.append(nums[a+i])
        return arr
        
