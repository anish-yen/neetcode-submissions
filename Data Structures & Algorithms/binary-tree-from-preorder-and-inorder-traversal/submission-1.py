# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        def dfs(pre, ino):
            if not pre:
                return None

            #need at least two to enforece order

            # Preorder is [root, left subtree, right subtree].
            root = TreeNode(pre[0])

            # Inorder is [left subtree, root, right subtree].
            # The root's index equals the number of nodes before it.
            left_size = ino.index(root.val)

            # Preorder skips the root at index 0 and takes left_size nodes.
            # Inorder takes everything before the root.
            root.left = dfs(pre[1:left_size + 1], ino[:left_size])

            # Both slices take everything after the root and left subtree.
            root.right = dfs(pre[left_size + 1:], ino[left_size + 1:])

            return root

        return dfs(preorder, inorder)


