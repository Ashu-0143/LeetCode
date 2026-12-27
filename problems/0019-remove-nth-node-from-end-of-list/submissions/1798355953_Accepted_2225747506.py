
class Solution(object):
    def loop(self,node):
        global c,i
        if node:
            self.loop(node.next)
            i+=1
            if i-1==c:
                node.next=node.next.next
                
        return node
    def removeNthFromEnd(self, head, n):
        global c,i
        i=0
        c=n
        h=self.loop(head)
        if i==n:
            return head.next
        return h
        
