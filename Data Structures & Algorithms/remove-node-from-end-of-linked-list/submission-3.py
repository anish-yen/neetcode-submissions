# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        length = 0

        ptr =head
        length =0
        #count length of linked list
        while ptr:
            length+=1
            ptr = ptr.next
        
        # edge case The first node is the one to remove.
        if n == length:
                return head.next
    
        curr= head

        for i in range(length-n-1): #want to land on the node right befroe the one to be removed
            curr = curr.next

        curr.next= curr.next.next
        return head
