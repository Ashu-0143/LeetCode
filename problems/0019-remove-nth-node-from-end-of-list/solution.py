# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:


    def loop(self,node):
        global c,i
        if node:
            self.loop(node.next)
            i+=1
            if i-1==c:
                node.next=node.next.next
                
        return node
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        global c,i
        i=0
        c=n
        h=self.loop(head)
        if i==n:
            return head.next
        return h
        
