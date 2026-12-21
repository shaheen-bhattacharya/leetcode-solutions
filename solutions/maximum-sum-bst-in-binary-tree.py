# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxSumBST(self, root: TreeNode | None) -> int:
        res = -inf
        def dfs(node):
            nonlocal res
            if not node:
                return True, 0
            res = max(res, node.val)

            lgood, lval = dfs(node.left)
            rgood, rval = dfs(node.right)

            l = node.left.val if node.left else -inf
            r = node.right.val if node.right else inf
             
            if not (l < node.val < r and lgood and rgood):
                return False, -1
            res = max(res, lval + rval + node.val)
            return True, lval+rval+node.val
        dfs(root)
        return res
            
             