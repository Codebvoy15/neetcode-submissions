# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        result =[]
        if root is None:
            return []

        queue = deque([root])
        while queue:

            levelsize = len(queue)  # Recalculate for every level

            for i in range(levelsize):

                node = queue.popleft()  # Remove one node per iteration

                if i == levelsize - 1:
                    result.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

        return result