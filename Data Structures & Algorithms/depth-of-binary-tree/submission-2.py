# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        #this is a depth first search problem 
        #we will solve this using the depth first search

        #we need to do a post order traversal in order to see all the children and know that we reaches the end
        #how do we track to root, I don't want it to reset once we set it to 0


        if not root: #handle the base case if it's an empty tree return 0 as there is clearly no depth to it
            return 0
        #here we add one (the root) + the max of each child's max depth, this will then recursivley go to each child when it reaches each child down in the tree it will add 1 because the node we are evaluating from will be the root node, it will add + 1 each time it goes to anotehr node
        return 1 + max(self.maxDepth(root.left) , self.maxDepth(root.right))
        


      