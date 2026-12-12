# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if (p and not q) or (q and not p):
            return False
        
        if p is None and q is None:
            return True

        if p.val != q.val:
            return False
        
        return True and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)