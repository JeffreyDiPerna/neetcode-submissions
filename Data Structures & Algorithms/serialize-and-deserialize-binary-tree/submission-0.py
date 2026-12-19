# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    #this proejct is expected to be done in one pass through O(n) time

    #how can we condense the tree into a string and preserve it's value
    #we can keep the numbers as their value and then add positional information to each one alongside it to make indications on where it goes in the tree
    #we can choose a traversal and then create the tree from that 

    #how shoudl we traverse the tree when creating the string, 
    #breadth first search make the most sense in my mind/ both can probably be done but that's the first solution that I have come to
    

    #what information would we need to recreate the tree, the value and the 2 children
    #I can just add those values in to the string in the serialization function
    #then it can be recreated using the deserlization function

    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root: #if the root is null we retrun N, this is how we mark null values in the string
            return "N"
        #we create a queue for our breadth first search through the tree
        res = [] #this will hold our final string
        queue = deque([root]) #this will hold the tree nodes while we traverse them
        while queue: #while there are elements in the queue(we have not finished traversing the tree)
            node = queue.popleft() #remove the top elemenet in the queue (first in first out design)
            if not node: #if the node is NULL mark it N in the strign 
                res.append("N")
            else: 
                #we add the value of the node in the string
                res.append(str(node.val))
                #we add the left and right children to the queue to be travrsed as well (even if they are null as that's important to our tree structure)
                queue.append(node.left)
                queue.append(node.right)
        #we add all our values we saved in res together into a string seperated by ", " to indicate different nodes
        return ",".join(res)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        vals = data.split(",") #first we splt the values using , as the marker
        #this created an element in the list for each character in the string
        #if the value is N that means it's null so we add the null value to the tree
        if vals[0] == "N":
            return None
        #the root we are evaluating is always the 0 index in the vals array
        root = TreeNode(int(vals[0]))
        #we then use the same breadth first search traversal to reconstruct the tree
        queue = deque([root])
        index = 1 #we start at index 1 because we need a value in the queue (which is index 0) to start the traversal loop for BFS
        while queue:
            #we remove the first node in the queue and evaluate it
            node = queue.popleft()
            #if the value is not NULL
            if vals[index] != "N":
                #we create a tree node for the left child
                node.left = TreeNode(int(vals[index]))
                #we add the left node to the queue to be created
                queue.append(node.left)
            #we increment the index
            index += 1
            if vals[index] != "N": #if the node is not NULL
                #we create a right child for it and add it to the queue to be created in the tree
                node.right = TreeNode(int(vals[index]))
                queue.append(node.right)
            #incrmenet the queue
            index += 1
        #we return the root of the tree in the end
        return root
