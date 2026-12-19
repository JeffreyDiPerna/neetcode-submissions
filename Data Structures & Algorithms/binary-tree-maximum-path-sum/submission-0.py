# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        #input a tree, output an integer
        #we must find the max path in the tree
        #the nodes just need to be connected they don't have to point in those directions
        #we can go from child to parent in a path
        #o(n) expected time we should be able to do this in 1 pass through
        #we can build this by continuously tracking our max path
        #the max path starts by default at the root
        #we evaluate the left child and the right child
        #if the parent those 2 children is non-negative then it makes sense to combine them into the same path to create the maximum path
        
        res = [root.val] #this is the value we will use to store our result we initilialize it at 0


        def dfs(root): #this is our helper function to search through the tree
            if not root: #is the root is empty we will return 0, this is out base case for when we cannot traverse any more so there will be no change to the path that it creates
                return 0

            #we explore the left and right children of the root
            leftMax = dfs(root.left)
            rightMax = dfs(root.right)
            #because there are negative values we compare the max value to 0 if it's less we return 0 becasue we can choose to not add that node into the path
            leftMax = max(leftMax, 0)
            rightMax = max(rightMax, 0)

            #we set result to be equal to either it's current best result or the value when we split at this root, depending on which is larger
            #this helps us determien when is the best node to split in the tree for our path, root.val + left + right checks if the node we are looking at is optimal to split from
            res[0] = max(res[0], root.val + leftMax + rightMax)
            #we then return the result of the best path withotu splitting so that we can evalute if splitting is better done at a differetn node higher in the tree
            return root.val + max(leftMax, rightMax)

        dfs(root) #we call the function to start the recursive loop
        return res[0] #return our final answer
 
