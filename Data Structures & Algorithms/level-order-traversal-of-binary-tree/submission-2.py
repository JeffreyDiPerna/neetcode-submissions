# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        #input tree, output list of lists

        #we will binary search through the tree iterativley using a queue

        #at each level of the binary search we will add those values into the resulting list
        #at the end we will return that list

        q = deque() #we initiliaze the list
        res = [] #initialize output

        if root:
            q.append(root) #starting the queue with the root
        else: #handling the base case of empty trees
            return res

        while q: #q will be the queue for each lelve of the binary search when it's empty we are done     
            level = [] # this array will track the level of each set of nodes to create the sublists of our outputs
            #this will also reset the level after every level
            for i in range(len(q)): #loop through the queue
                curr = q.popleft()#we remove the node we are ealuating from the queue
                #adding the current nodes children if they exist
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
                
                level.append(curr.val) #we add the current nodes to that level
            res.append(level)
        
        return res #get our final output




        