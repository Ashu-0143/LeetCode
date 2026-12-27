class Solution(object):
    def trafficSignal(self, timer):
        return "Green" if timer==0 else "Orange" if timer==30 else "Red" if 30<timer<=90 else "Invalid"
        
