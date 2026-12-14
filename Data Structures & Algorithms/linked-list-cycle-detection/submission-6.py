# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        if fast is None:
            return False
        while fast:
            if slow.next != None:
                slow = slow.next
            if fast.next != None:
                fast = fast.next
                if fast.next != None:
                    fast = fast.next
                    if slow == fast:
                        return True
                else:
                    return False
            else:
                return False
        return False