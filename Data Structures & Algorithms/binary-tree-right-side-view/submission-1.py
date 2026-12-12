# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        #bfs right-side view- what see per level, not all node
        #dfs go right first and track depth

        #visit right child before left and each depth

        res = []
        def dfs(node, depth):
            if not node:
                return
            if depth == len(res):
                res.append(node.val)
            dfs(node.right,depth+1)
            dfs(node.left, depth+1)
        dfs(root, 0)
        return res