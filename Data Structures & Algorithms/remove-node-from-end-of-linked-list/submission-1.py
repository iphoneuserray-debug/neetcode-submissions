# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        start = head
        def dfs(head, prev):
            nonlocal start
            if head == None:
                return 0
            count = dfs(head.next, head) + 1

            if count == n:
                if prev == None:
                    start = head.next
                else:
                    prev.next = head.next
                
            return count
        
        dfs(head, None)
        return start
        