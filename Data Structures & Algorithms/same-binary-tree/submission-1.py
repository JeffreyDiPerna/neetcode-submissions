# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        #input 2 trees output True or False
        ##we must traverse both trees at the same time
        #if we find any differences in the trees we return false
        #if we get to the end without spotting any differences return true
        #let's start with base cases

        #we can solve this recursivley by going through each one checking if they match or not
        #we can make the evaluations in this funciotn for the root(current node being equaluated)
        #then we set it right and left
        #we will be doign this recursivley

        #we must find all the reasons it would be false 
        #if all those conditiosn are wrong then we return true
        #we can AND the statement for both the left and right node for both p and q

        if not p and not q: #base case if both are don't exist
            return True

        if p and q and p.val == q.val: #we will traverse both teh trees if the roots match
            #if both are valid we check for both, once they reach the bottom of both and p and q are null that means that on that side of the tree they are matching otherwise we return false because they're don't match
            return self.isSameTree(p.right, q.right) and self.isSameTree(p.left, q.left)
        else:
            return False
        
        

