class Solution:
    def reverse(self, x: int) -> int:
        r= int(str(x)[::-1].replace("-","")) 
        if r <= 2147483647:
            return r*-1 if x<0 else r 
        else :
            return 0
        
        
