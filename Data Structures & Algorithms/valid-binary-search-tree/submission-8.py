# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        #input a tree, ouput a boolean value
        #we check if the right subtree is greater
        #we check if the left subtree is less

        #we will only be evalating children
        #the only time we need to evaluate the root is if it's null
        #we check the children till we get a null value for the root
        #when we get the null value we can return true, as thsi would still be valid for the base case
        #we can recursivley check the left and right children recursivley



        def valid(node, left, right): #we create a helper function to determine if each node is valid
            if not node: #if the node is empty then it's valid as an empty tree is a valid binary search tree
                return True
            #if the node isn't between the left and right values then it's false and we return that valie
            if not (left < node.val < right):
                return False

            #we then recursivley check the value of each tree 
            #when we evaluate the left node we update the left value to be the previus node we visited to ensure that it's between them, vice versa for the right node
            return valid(node.left, left, node.val) and valid(
                node.right, node.val, right
            )
        #in the main function we call the helper function with bounds of negative and postive infinity because anything between that is valid
        return valid(root, float("-inf"), float("inf"))
