# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        #fast slow pointer whenever need to meet in middle

        slow = head
        fast = head

        while fast.next and fast.next.next: #reorder linked list need to stop at end no cycle
            slow=slow.next
            fast= fast.next.next
            if slow == fast:
                break
            #slow stops on middle if odd dont even need fast at the end

        #reverse second-half linked-list
        curr =slow.next
        slow.next = None #break luink
        prev = None
        while curr: #handles leftover nodes as well
            temp = curr.next
            curr.next= prev
            prev = curr
            curr = temp


        #Merge the two halves, using temporary variables to save the .next pointers.
        l,r = head, prev #prev points at and of list or start of reverse list now

        while l and r:
            temp1 = l.next
            temp2 = r.next
            l.next = r
            l=temp1
            r.next= l
            r= temp2

