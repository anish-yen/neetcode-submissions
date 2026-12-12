class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        positions = {value: i for i, value in enumerate(inorder)}

        def dfs(pre_start, in_left, in_right):
            # The inorder range is [in_left, in_right).
            if in_left == in_right:
                return None

            root_value = preorder[pre_start]
            root = TreeNode(root_value)

            root_index = positions[root_value]
            left_size = root_index - in_left

            # The left subtree starts right after the root in preorder.
            root.left = dfs(pre_start + 1, in_left, root_index)

            # The right subtree starts after the root and all left nodes.
            root.right = dfs(pre_start + 1 + left_size, root_index + 1, in_right)

            return root

        return dfs(0, 0, len(inorder))