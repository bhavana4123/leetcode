"""
# Definition for a Node.
class Node(object):
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children
"""

class Solution(object):
    def maxDepth(self, root):
        if not root:
            return 0 
        maxi = 0 
        for child in root.children:
            maxi = max(maxi, self.maxDepth(child))
        return maxi + 1
        