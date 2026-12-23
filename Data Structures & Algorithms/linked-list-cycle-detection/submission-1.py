# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False
        def loop(head1, head2):
            if not head1.next or not head2.next or not head2.next.next:
                return False
            if head1 == head2 and head1 != head:
                return True
            
            return loop(head1.next, head2.next.next)
        
        return loop(head, head)
            