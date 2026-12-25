class Solution(object):
    def bulbSwitch(self, n):
        a=[False]*n
        for k in range(1,n+1):
            temp=k
            while temp<=n:
                a[temp-1]=True if a[temp-1]==False else False
                temp+=k
        return a.count(True)
