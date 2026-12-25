class Solution:
    def reverse(self, x: int) -> int:
        r = str(x)[::-1].replace("-", "")
        limit = "2147483648" if x < 0 else "2147483647"
        if len(r) == 10 and r > limit:
            return 0
            
        return -int(r) if x < 0 else int(r)
