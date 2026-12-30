# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length=0
        temp=head
        while(temp):
            length+=1
            temp=temp.next
        if length-n==0:
            return head.next
        
        tmp=head
        for i in range(length-1):
            if i+1 ==length-n:
                tmp.next=tmp.next.next
                break
            tmp=tmp.next
        return head
        