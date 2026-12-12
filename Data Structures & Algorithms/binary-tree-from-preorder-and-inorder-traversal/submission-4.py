# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from typing import List, Optional

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        """
        Construct a binary tree from preorder and inorder traversal arrays.
      
        Args:
            preorder: List of node values in preorder traversal
            inorder: List of node values in inorder traversal
          
        Returns:
            Root node of the constructed binary tree
        """
      
        def build_subtree(preorder_start: int, inorder_start: int, subtree_size: int) -> Optional[TreeNode]:
            """
            Recursively build a subtree.
          
            Args:
                preorder_start: Starting index in preorder array for current subtree
                inorder_start: Starting index in inorder array for current subtree
                subtree_size: Number of nodes in current subtree
              
            Returns:
                Root node of the subtree
            """
            # Base case: empty subtree
            if subtree_size <= 0:
                return None
          
            # The first element in preorder segment is always the root
            root_value = preorder[preorder_start]
          
            # Find root's position in inorder array
            root_inorder_index = inorder_index_map[root_value]
          
            # Calculate size of left subtree
            left_subtree_size = root_inorder_index - inorder_start
          
            # Recursively build left subtree
            # Left subtree in preorder: starts right after root
            # Left subtree in inorder: starts at inorder_start
            left_child = build_subtree(
                preorder_start + 1, 
                inorder_start, 
                left_subtree_size
            )
          
            # Recursively build right subtree
            # Right subtree in preorder: starts after root and left subtree
            # Right subtree in inorder: starts after root
            right_child = build_subtree(
                preorder_start + 1 + left_subtree_size,
                root_inorder_index + 1,
                subtree_size - left_subtree_size - 1
            )
          
            # Create and return the root node with its children
            return TreeNode(root_value, left_child, right_child)
      
        # Create a hashmap for O(1) lookup of indices in inorder array
        inorder_index_map = {value: index for index, value in enumerate(inorder)}
      
        # Build the entire tree starting from index 0 in both arrays
        return build_subtree(0, 0, len(preorder))
