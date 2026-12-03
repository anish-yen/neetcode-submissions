# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        #function, base cases, left subtree function, right subtree function, join results
        #compare depth level order traversal

        result = []

        def dfs(node, depth):
            if node is None:
                return

            if depth == len(result):
                result.append(node.val) #for depth append rightmost

            # Visit both children here. if already have one for the depth
            dfs(node.right, depth + 1)
            dfs(node.left, depth + 1)

        dfs(root, 0)
        return result
            
        #level-order traversal