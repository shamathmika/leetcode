# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        io = []
        def dfs(root):
            if not root:
                return

            dfs(root.left)

            if self.k == 0:
                return

            io.append(root.val)
            self.k -= 1
            
            dfs(root.right)

        self.k = k
        dfs(root)
        return io[-1]