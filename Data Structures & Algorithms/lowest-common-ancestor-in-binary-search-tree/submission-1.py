# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        #key intuition understand bst ordering
        #if diff sides based on smaller number value nothing below can have diff orderign- that is lowestCommonAncestor
        #use bst condition

        def dfs(node):
            #if not node:
               # return None
            if p.val < node.val and q.val<node.val:
                return dfs(node.left)
            elif p.val > node.val and q.val>node.val:
                return dfs(node.right)
           # if min(p.val, q.val) <= node.val <= max(p.val, q.val): #or can remove this 
            return node
        return dfs(root)