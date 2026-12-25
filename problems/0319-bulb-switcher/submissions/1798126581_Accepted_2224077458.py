class Solution(object):
    def bulbSwitch(self, n):
        count = 0
        i = 1
        while i * i <= n:
            count += 1
            i += 1
        return count


# class Solution(object):
#     def bulbSwitch(self, n):
#         i=0
#         a=[False]*n
#         for k in range(1,n+1):
#             temp=k
#             while temp<=n:
#                 a[temp-1]=True if a[temp-1]==False else False
#                 temp+=k
#         return (a.count(True))
