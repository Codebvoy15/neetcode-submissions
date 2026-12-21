# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
       
        # 1. Find the middle
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Cut into two lists
        second = slow.next
        slow.next = None

        # 2. Reverse the second half
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt

        # 3. Merge alternately
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next   # save both
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2             # move both