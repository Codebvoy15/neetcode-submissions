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

        # we need a map 
        oldCopy = {None:None}

        cur = head 
        while cur:
            # just create new nodes and then copy the nodes into a hashmap
            copy = Node(cur.val) 
            oldCopy[cur] = copy
            cur = cur.next

        cur = head
        while cur:
            # fetch the copy 
            copy = oldCopy[cur]
            # get its next and randoms and return it 
            copy.next = oldCopy[cur.next]
            copy.random = oldCopy[cur.random]

            cur = cur.next
        
        return oldCopy[head]
        