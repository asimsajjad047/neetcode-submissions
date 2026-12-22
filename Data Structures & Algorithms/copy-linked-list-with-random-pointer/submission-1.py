"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head == None:
            return None
        curr = head
        curr2 = Node(head.val)
        retVal = curr2
        copies = {}
        copies[None] = None
        while curr.next:
            copies[curr] = curr2
            curr2.next = Node((curr.next).val)
            curr, curr2 = curr.next, curr2.next
        copies[curr] = curr2
        for k, v in copies.items():
            if k is not None:
                v.random = copies[k.random]
        return retVal