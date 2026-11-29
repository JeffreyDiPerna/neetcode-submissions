# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        #always get the edge case down first 
        #for each node we need to check if they exist
        #then we check if the values are the same
        #we can use recrusxion to check the left and right subtrees for each node
        #the logic in the funciton will just be for the parent node

        if not p and not q: #if both don't exist that would match
            return True
        
        if not p or not q: #if one of them doesn't exist that would not match
            return False
        
        if p.val != q.val:
            return False
        
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

