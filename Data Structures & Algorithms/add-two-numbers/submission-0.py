# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        cur1 = l1
        cur2 = l2
        res = ListNode(-1)
        prev = res
        while cur1 or cur2 or carry:
            if cur1:
                v1 = cur1.val
            else:
                v1 = 0
            if cur2:
                v2 = cur2.val
            else:
                v2 = 0
            
            
            prev.next = ListNode((v1 + v2 + carry) % 10)
            prev = prev.next
            carry = (v1 + v2 + carry) // 10
            if cur1 != None:
                cur1 = cur1.next
            if cur2 != None:
                cur2 = cur2.next
        return res.next
            