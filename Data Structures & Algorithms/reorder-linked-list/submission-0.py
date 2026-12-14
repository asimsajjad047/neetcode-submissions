# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        curr = head
        nodes = []
        while curr:
            nodes.append(curr)
            curr = curr.next
        length = len(nodes)

        curr = head
        retVal = curr

        left = 0
        right = length-1
        current = left
        while left <= right:
            if current == left:
                curr.next = nodes[left]
                curr = curr.next
                left += 1
                current = right
            else:
                curr.next = nodes[right]
                curr = curr.next
                right -= 1
                current = left
        curr.next = None
        return None