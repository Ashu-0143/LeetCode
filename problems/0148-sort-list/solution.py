class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        dummy=ListNode(0)
        dummy.next=head
        temp=dummy.next
        arr=[]
        while head:
            arr.append(head.val)
            head=head.next
        arr=sorted(arr)
        head=dummy.next
        i=0
        while head:
            head.val=arr[i]
            i+=1
            head=head.next
        return dummy.next
