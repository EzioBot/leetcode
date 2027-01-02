# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def kthSmallest(self, root, k):
        """
        :type root: Optional[TreeNode]
        :type k: int
        :rtype: int
        """
        node = root 
        stack = [] 
        while True: 
            while node: 
                stack.append(node) 
                node = node.left 
                # Travers full left side 
            node = stack.pop() #remove the last elem 
            k -= 1 
            if k == 0: 
                return node.val 
            
            node = node.right 