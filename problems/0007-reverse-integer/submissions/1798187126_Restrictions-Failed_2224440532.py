class Solution:
    def reverse(self, x: int) -> int:
        r= str(x)[::-1].replace("-","")
        if int(r) <= 2147483647:
            return int(r)*-1 if x<0 else int(r) 
        else :
            return 0
        
        
