# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #we must reverse the binary tree
        #output is the root node of the binary tree when we are done
        #we must swap the right and left child in each node
        #we will go depth first search to get all them swapped recursivley 

        if not root: #base case if the tree is empty
            return None
        
        #swapping the left and right root using a temp variable
        temp = root.left
        root.left = root.right
        root.right = temp

        #recursivley call the function
        #we are doing depth first search so we call the left first this will go all the way down in pre order traversal then when we do all the left trees we will do the right tree
        self.invertTree(root.left)
        self.invertTree(root.right)

        #return our root once we finish the problem
        return root