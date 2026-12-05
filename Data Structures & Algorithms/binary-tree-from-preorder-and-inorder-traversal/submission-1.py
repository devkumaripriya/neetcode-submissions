
class Solution:
    def buildTree(self, preorder, inorder):

        index_map = {value: i for i, value in enumerate(inorder)}
        self.pre_idx = 0

        def helper(left, right):
            if left > right:
                return None

            # First element of preorder is root
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1

            root = TreeNode(root_val)

            # Find root position in inorder
            mid = index_map[root_val]

            # Build left and right subtrees
            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)

            return root

        return helper(0, len(inorder) - 1)
