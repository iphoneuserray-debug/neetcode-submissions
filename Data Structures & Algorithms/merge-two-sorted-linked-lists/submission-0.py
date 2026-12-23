# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        def dfs(list1, list2):
            if list1 == None or list2 == None:
                return
            if list1.val <= list2.val:
                tmp = list1.next
                list1.next = list2
                dfs(tmp, list1.next)
            else:
                tmp = list2.next
                list2.next = list1
                dfs(tmp, list2.next)
        dfs(list1, list2)
        if list1 == None:
            return list2
        elif list2 == None:
            return list1
        elif list1.val <= list2.val:
            return list1
        else:
            return list2