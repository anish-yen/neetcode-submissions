# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        if not root:
            return []
        
        res = []
        q = deque([root])

            #level is done
            #

        while q:
            level = []
            for i in range(len(q)): #number of elements in that level
            # u record values process the children, and add that level res
            #level order 
                curr = q.popleft()
                level.append(curr.val)
                
                if curr.left:
                    q.append(curr.left) 
                if curr.right:
                    q.append(curr.right)
            res.append(level)
        return res                    

