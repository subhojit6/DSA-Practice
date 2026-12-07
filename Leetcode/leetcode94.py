class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        values = []
        def dfs(root):
            if root is None:
                return
            
            dfs(root.left)
            values.append(root.val)
            dfs(root.right)

        dfs(root)
        return values