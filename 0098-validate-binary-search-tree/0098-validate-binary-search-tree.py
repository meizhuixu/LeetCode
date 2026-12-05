# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        self.max_left = float('-inf')

        def inorder(node):
            if not node:
                return True

            l = inorder(node.left)

            if node.val <= self.max_left:
                return False
            self.max_left = node.val

            r = inorder(node.right)
            return l and r

        return inorder(root)


            
        