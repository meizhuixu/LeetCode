# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def generateTrees(self, n: int) -> list[TreeNode | None]:
        def build(start, end):
            if start > end:
                return [None]

            res = []
            for val in range(start, end + 1):
                left_part = build(start, val - 1)
                right_part = build(val + 1, end)
                for l in left_part:
                    for r in right_part:
                        root = TreeNode(val)
                        root.left = l
                        root.right = r
                        res.append(root)

            return res

        return build(1, n)
        