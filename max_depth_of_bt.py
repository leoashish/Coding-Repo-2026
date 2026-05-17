class TreeNode:
     def __init__(self, val: int, left: 'TreeNode' = None, right: 'TreeNode' = None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def util(self, root:TreeNode) -> int:
        if root == None:
            return 0
        return 1 + max(self.util(root.left), self.util(root.right))
        
    def maxDepth(self, root: TreeNode) -> int:
        return self.util(root)