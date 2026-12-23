# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        st1 = []
        st2 = []
        curr1 = l1
        curr2 = l2
        while curr1 or curr2:
            if curr1:
                st1.append(curr1.val)
                curr1 = curr1.next
            if curr2:
                st2.append(curr2.val)
                curr2 = curr2.next
        num1 = ''
        num2 = ''
        if st1:
            for i in range(len(st1)):
                num1 = num1 + str(st1.pop())
        if st2:
            for i in range(len(st2)):
                num2 = num2 + str(st2.pop())
        num1 = int(num1)
        num2 = int(num2)
        num3 = num1 + num2
        num3 = str(num3)
        curr3 = ListNode()
        retVal = curr3
        three = []
        for ch in num3:
            three.append(ch)
        three.reverse()
        for item in three:
            curr3.next = ListNode(int(item))
            curr3 = curr3.next
        return retVal.next