# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        #input a tree and 2 nodes, output a node
        #we need to find the lowest possible value ancestor of both nodes
        #p will never equal q
        #the tree will never be NULL
        #p and q will both exist in the binary search tree

        #we know both p and q
        #the ancestor is between the values of both p and q
        #we are going to search through the tree
        #if the value of the root is between p and q (this includes if it's the value of one of them)
        #if root.val is <= to p and root.val >= q

        curr = root #keep a current value to track where we are
        #the root we are on will never be NULL

        while curr: #will always be true as the root will never be NULL
            if p.val < curr.val and q.val < curr.val:#if both values are less than teh lowest common ancestor must be on the left of the binary search tree since the correct value will be between them
                curr = curr.left
            elif p.val > curr.val and q.val > curr.val: #if both values are greater the lowest common ancestor must be in a right subtree
                curr = curr.right
            else:
                #if both are neither greater or less then it will be within the bounds meaning that it is our lowest commong ancestor
                return curr
       


        


        



