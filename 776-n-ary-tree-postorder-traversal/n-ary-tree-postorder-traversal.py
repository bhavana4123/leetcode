"""
# Definition for a Node.
class Node(object):
	def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution(object):
    def postorder(self, root):
        if not root:
            return 
        res = []
        def dfs(node):
            if not node:
                return 
            for child in node.children:
                dfs(child)
            res.append(node.val)
        dfs(root)
        return res

        