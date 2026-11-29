# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        #this is just binary search
        #we have a sublist for each height in the list
        #we can solve this iterativley using the queue 
        result = []

        
        q = collections.deque() #this intiliazes the queue
        q.append(root) #intialize the queue
        #how can we determine when we got to the next level
        #we do that when we access the children of the nodes at that level
        #we use the queue to manage this, when we access the children of that node we remove it
        #how do we know if we have searched all the children

        while q: #while the queue has elements
            qLen = len(q) #lenght of the queue
            level = [] #level array
            for i in range(qLen): #for the length of hte queue 
                node = q.popleft() #node is the first element in the queue which we remove
                if node: #if there is a node
                    level.append(node.val)#we add it to the leve
                   #add the left and right children in the queue
                    q.append(node.left)
                    q.append(node.right)
            #if there were elements in the level append them to the result
            if level:
                result.append(level)

        #return the final result
        return result



        