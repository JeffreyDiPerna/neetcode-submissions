# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #input binary search tree and k value, input integer value of the node

        #constraints, the tree will never be null

        #if we do an in order traversal then we will process nodes in the ascending order
        #smallest value first then largest
        #we visit the left child first because we start smallest to largest

        #we can implement this as a stack based search

        stack = [] #we start by initialixing the stack
        curr = root #we set out current pointer to start at the root

        while stack or curr: #while there are still nodes left to visit or the current value is null we have reacehd the end
            while curr: #while we can still travel left
                stack.append(curr) #we push the current on to the stack
                curr = curr.left #we got to the left node
                #because we are doing in order traversal to find the values in ascending order
            #once we have gone all the way left we start evaluating
            #we pop values to evaluation them from teh stack
            curr = stack.pop()
            #decrement the k value till we reach 0, wehn we reach 0 we have our value
            k -= 1
            if k == 0:
                #when k = 0 we fundthe value so we return
                return curr.val
            #travers the right child next to get the values in order
            curr = curr.right
            

