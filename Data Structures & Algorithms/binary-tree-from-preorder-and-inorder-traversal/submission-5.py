# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        positions = {value: i for i, value in enumerate(inorder)}

        def dfs(pre_start, in_left, in_right):
            if in_left == in_right:
                return None

            root = TreeNode(preorder[pre_start])
            root_index = positions[root.val]

            root.left = dfs(pre_start + 1, in_left, root_index)
            root.right = dfs(
                pre_start + 1 + (root_index - in_left),
                root_index + 1,
                in_right,
            )

            return root

        return dfs(0, 0, len(inorder))