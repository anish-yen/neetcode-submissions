# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        
        def dfs(node, key):
            if node is None:
                return None
            
            if key < node.val:
                node.left = dfs(node.left, key)

            elif key>node.val:
                node.right = dfs(node.right, key)
            
            
            else: #if node.val == key
                if not node.left:
                    return node.right
                
                if not node.right:
                    return node.left
                if node.left and node.right:
                    temp =node.right
                    while temp.left: #largest key on left or smallest on right, inorder sucessor
                        temp =temp.left
                    node.val = temp.val
                    node.right = dfs(node.right, temp.val)
            return node
        return dfs(root, key)
                
