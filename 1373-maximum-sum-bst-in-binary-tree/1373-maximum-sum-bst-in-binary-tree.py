# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxSumBST(self, root: TreeNode | None) -> int:
        self.max_sum = 0

        def postorder(node):
            if not node:
                return (True, float('inf'), float('-inf'), 0)

            l_bst, l_min, l_max, l_sum = postorder(node.left)
            r_bst, r_min, r_max, r_sum = postorder(node.right)

            if l_bst and r_bst and l_max < node.val and r_min > node.val:
                curr_sum = l_sum + r_sum + node.val
                self.max_sum = max(self.max_sum, curr_sum)
                return (True, min(node.val, l_min), max(node.val, r_max), curr_sum)

            return (False, 0, 0, 0)

        postorder(root)
        return self.max_sum







        