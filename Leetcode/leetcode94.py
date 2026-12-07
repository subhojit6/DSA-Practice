class TreeNode:
    def __init__(self, val):
        self.val= val
        self.right = None
        self.left = None
        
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