class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        dummy = ListNode(0, head)  # Dummy node before head

        cur = head
        count = 0

        while cur is not None:     # First pass: count nodes
            count += 1
            cur = cur.next

        cur = dummy                # Restart from dummy

        for i in range(count - n): # Reach node before target
            cur = cur.next

        cur.next = cur.next.next   # Skip the target node

        return dummy.next          # Return updated head