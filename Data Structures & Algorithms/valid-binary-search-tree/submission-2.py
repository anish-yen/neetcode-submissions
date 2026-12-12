# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
       #info pass down, min/max 
        def dfs(node, low, high):
            if not node:
                return True
            
            #if right side greater min left side less than max
            if not ( low<node.val <high): # binary condition general case what is true
                return False
            
            return dfs(node.left, low, node.val) and dfs(node.right, node.val, high) 
            #if go right has to greater
        return dfs(root, float("-inf"), float("inf"))