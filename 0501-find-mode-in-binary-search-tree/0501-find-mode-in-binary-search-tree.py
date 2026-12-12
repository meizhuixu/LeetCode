# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findMode(self, root: Optional[TreeNode]) -> List[int]:
        def traversal(node):
            if not node:
                return

            self.hashmap[node.val] += 1
            traversal(node.left)
            traversal(node.right)

        self.hashmap = defaultdict(int)
        traversal(root)
        max_count = max(self.hashmap.values())
        result = []
        for key, value in self.hashmap.items():
            if value == max_count:
                result.append(key)

        return result