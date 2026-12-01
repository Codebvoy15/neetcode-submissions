# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        

        def validate(root, min, max):
             # check the base case 
            if root is None:
                return True 

            if root.val<=min or root.val>=max:
                return False

            leftvalid = validate(root.left, min, root.val)
            rightvalid = validate(root.right, root.val, max)

            return leftvalid and rightvalid

        return validate(root, float('-inf'), float('inf'))
            

            