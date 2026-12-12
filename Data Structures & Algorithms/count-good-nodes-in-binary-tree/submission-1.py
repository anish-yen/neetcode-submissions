# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        #keep track of max value in this case want to see traversing if nothing larger than good node
        #child> max- update max 
        #if return number - promise consistent meaning choice and how to combine result
        #return node or nothing return none for empty

     
        #res = 0
        def dfs(node, best):
            if not node:
                return 0 #if not exists than zero subtrees from that side 
            res =0
            if node.val>= best:
                res = 1 #counts as good node
            
            best= max(best,node.val) #update best

            return dfs(node.left, best) + dfs(node.right, best) + res
        return dfs(root, float("-inf"))