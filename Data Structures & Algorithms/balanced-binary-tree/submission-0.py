# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:


        def dfs(node, height):  # FIX: accept height as an argument
            if not node: #base case
                return height

            left = dfs(node.left, height + 1) #calls
            right = dfs(node.right, height + 1)

            if left == -1 or right == -1 or abs(left - right) > 1: #failing conditions
                return -1

            return max(left, right)  # You already added 1 on the way down what carrying each call

        return dfs(root, 0) != -1