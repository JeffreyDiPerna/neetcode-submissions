# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        #nodes can be descendants of themselves
        #we can use depth first search and keep a tracker to which one brings in the lowest one
        #we can use the min() operation and make function call inside of it
        #we first consider the base case
        #we don't need to travers the tree we can just determine
        #we just need to know if they are both greater than or less than the root 

        #determine if lowest common ancestor
        curr = root

        while curr:
            if p.val > curr.val and q.val > curr.val:
                curr = curr.right
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left
            else:
                return curr



        



