# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        def findMid(h1, h2):
            if not h1 or not h2.next or not h2.next.next:
                return h1
            return findMid(h1.next, h2.next.next)
        
        def reverse(head, prev):
            if not head:
                return prev
            tmp = head.next
            head.next = prev
            return reverse(tmp, head)
        
        def merge(h1, h2):
            if not h1 or not h2:
                return h1 or h2
            tmp1 = h1.next
            tmp2 = h2.next
            h1.next = h2
            h2.next = merge(tmp1, tmp2)
            return h1
        
        mid = findMid(head, head)
        h2 = mid.next
        mid.next = None
        h2 = reverse(h2, None)
        merge(head, h2)


                
