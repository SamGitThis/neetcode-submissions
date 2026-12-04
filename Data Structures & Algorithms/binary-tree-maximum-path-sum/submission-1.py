# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        msum = float("-inf")
        if not root:
            return 0
        
        if not root.left and not root.right:
            return root.val

        def find(root):
            nonlocal msum
            if root is None:
                return 0

            l = find(root.left)
            r = find(root.right)

            if l < 0:
                l = 0
            if r < 0:
                r = 0

            msum = max(l+r+root.val, msum)

            return root.val + max(l, r)

        find(root)

        return msum