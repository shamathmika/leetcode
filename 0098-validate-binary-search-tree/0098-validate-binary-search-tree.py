# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def dfs(root):
            if root is None:
                return True
            
            if not dfs(root.left):
                return False
            if root.val <= self.prev:
                return False
            self.prev = root.val
            return dfs(root.right)

        self.prev = float("-inf")
        return dfs(root)