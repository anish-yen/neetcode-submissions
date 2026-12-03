# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(node, curr_max):
            if node is None:
                return 0
            count = 0
            if node.val>= curr_max: #count number of good nodes/valid paths based on max value
                count+=1
            new_max = max(curr_max, node.val) #update max based on largest value
            
            left = dfs(node.left, new_max) #check children
            right = dfs(node.right, new_max)
            return count+ left +right
        
        return dfs(root, float("-inf"))