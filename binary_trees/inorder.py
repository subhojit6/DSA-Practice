class TreeNode:
    def __init__(self, val):
        self.val= val
        self.right = None
        self.left = None

class Solution:
    def inorder_traversal(self, root: TreeNode | None):
        values = []
        def dfs(root):
            if root is None:
                return

            dfs(root.left)
            values.append(root.value)
            dfs(root.right)

        return values
