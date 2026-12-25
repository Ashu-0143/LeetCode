class Solution(object):
    def findDegrees(self, matrix):
        for ind,i in enumerate(matrix):
            matrix[ind]=sum(i)
        return matrix
        
