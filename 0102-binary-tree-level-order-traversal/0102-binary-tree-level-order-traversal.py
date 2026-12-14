# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        ret = []
        if not root:
            return ret
        
        q = deque([root])
        level = 0

        while q:
            ret.append([])
            l = len(q)
            for i in range(l):
                node = q.popleft()
                ret[level].append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            level += 1
        
        return ret