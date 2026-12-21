# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxSumBST(self, root: TreeNode | None) -> int:
        res = 0
        def dfs(node):
            nonlocal res
            if not node:
                return True, 0, -inf, inf

            lgood, lval, lmx, lmn = dfs(node.left)
            rgood, rval, rmx, rmn = dfs(node.right)

             
            if not (lmx < node.val < rmn and lgood and rgood):
                return False, -1, inf, -inf
            l, r = min(lmn, rmn, node.val), max(lmx, rmx, node.val)
            
            res = max(res, lval + rval + node.val)
            return True, lval+rval+node.val, l, r
        dfs(root)
        return res
            
             