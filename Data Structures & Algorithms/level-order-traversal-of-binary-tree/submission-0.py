# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        # we create an empty list to store the results 
        result= [] 

        if root is None:
            return []

        # create a queue to process all teh nodes at each level
        queue = deque([root])

       
        # while the queue is not empty , process its nodes 
        while queue:
            levelSize = len(queue)
            currentLevel = []

            for i in range (levelSize):
                node = queue.popleft()

                currentLevel.append(node.val)

                # if that node has a left or right, add those to the queue 

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            result.append(currentLevel)
        return result
            

