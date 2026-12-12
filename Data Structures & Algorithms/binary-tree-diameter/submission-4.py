# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        md = 0
        if not root or (not root.left and not root.right):
            return 0
            

        def diam(root):
            nonlocal md
            if not root:
                return 0

            l = diam(root.left)
            r = diam(root.right)

            md = max(l+r, md)

            return 1 + max(l, r)

        diam(root)
        return md

