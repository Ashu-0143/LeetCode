class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        a=[]
        for i in arr:
            if arr.count(i)==1:
                a.append(i)
        return a[k-1] if len(a)>=k else ''
