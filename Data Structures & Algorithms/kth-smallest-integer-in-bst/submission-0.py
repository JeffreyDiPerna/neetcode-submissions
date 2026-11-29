# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = [] #make a stack
        curr = root #current node that we are on

        while stack or curr: #stack track all the nodes then haven't been fully explored yet
        #once stack and curr are done we are done searching through the tree
            while curr:
                #while we are not on a null branch we go all the way left to start on the lowest value in the tree
                stack.append(curr)#add those values to the stack of elements that have not been full explored yet (we have only explored left child)
                #we keep traversing left till we can't any more 
                curr = curr.left #once there is no left child curr == NULL and the while curr loop will end
            #remove an item from the stack as it's the lowest number in the stack
            curr = stack.pop()
            #lower our counter (the counter starts at the k value)
            #if k is 5 k reduces by 1 every node we explore when it hits 0 we have foudn the kth element
            k -= 1
            #when k = 0 that is the right element
            if k == 0:
                #return the value of the kth element
                return curr.val
            #check the right child of current to see if it is the kth value
            #by doign this right check it ensure we check every value in the tree
            curr = curr.right