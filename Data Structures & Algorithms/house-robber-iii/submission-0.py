# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node:
                return(0,0)
            left=dfs(node.left)
            right=dfs(node.right)
            #Rob the current house
            rob=node.val+left[1]+right[1]
            #Do not rob the current house
            not_rob=max(left)+max(right)

            return(rob,not_rob)
        return max(dfs(root))