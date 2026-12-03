# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        #2 ptr approach, carry reverse 
        carry = 0

        l = l1
        r= l2
        dummy = ListNode(0)
        head = dummy

        while l and r or carry: #conditions
            
            if l is None:
                left=0
            else:
                left =l.val
            if r is None:
                right =0
            else:
                right = r.val 

            s = left + right + carry #establish values for sum
            dummy.next= ListNode((s%10)) #update next value
            carry = s//10 # recalc carry
            dummy = dummy.next
            if l:
                l = l.next #consider edge case if one longer than other
            if r:
                r = r.next
        
        return head.next
