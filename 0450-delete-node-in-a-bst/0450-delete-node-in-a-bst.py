# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        def preorder(node):
            if not node:
                return None

            if node.val == key:
                if not node.right:
                    return node.left
                elif not node.left:
                    return node.right
                else:
                    temp = node.right
                    while temp.left:
                        temp = temp.left
                    temp.left = node.left
                    return node.right

            node.left = preorder(node.left)
            node.right = preorder(node.right)
            return node

        return preorder(root)

            


        