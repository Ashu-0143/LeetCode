class Solution(object):
    def findDegrees(self, m):
        for i,j in enumerate(m):
            m[i]=sum(j)
        return m
        
