# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maximum=float('-inf')

        def dfs(node):
            if not node:
                return 0

            #Get maximum path sum from left and right
            left = max(0,dfs(node.left))
            right=max(0,dfs(node.right))

            #Maximum path passing through current node
            current_sum=node.val+left+right
            #update global maximum
            self.maximum=max(self.maximum,current_sum)

            #Return one-sided path to parent
            return node.val + max(left,right)
        dfs(root)

        return self.maximum
