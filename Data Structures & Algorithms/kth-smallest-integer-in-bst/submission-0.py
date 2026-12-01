# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        currentvalues=[]
        def inorder(root):
            if root is None:
                return 

        
            inorder(root.left)
            currentvalues.append(root.val)
            inorder(root.right)

        inorder(root)  # Start inorder traversal from the root

        return currentvalues[k - 1] 