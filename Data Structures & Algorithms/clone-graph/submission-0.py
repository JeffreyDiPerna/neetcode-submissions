"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: #if hte node is empty we return nothing, an empty node does not have an adjacenecy list
            return None

        oldToNew = {} #this is how we will recreate our graph using a set for the unique values in the graph
        oldToNew[node] = Node(node.val) #we are initializing the first node in the graph to be the initial node
        q = deque([node]) #we add that initial node to the queue

        while q: #while the q is not empty
            cur = q.popleft() #we will remove the index 0 value in the queue
            for nei in cur.neighbors: #we will traverse throguh each neighbour
                if nei not in oldToNew: #if the neighbour isn't in the new graph list 
                    oldToNew[nei] = Node(nei.val) #add it to the new graph list
                    q.append(nei) #we add that neighbour to the queue
                oldToNew[cur].neighbors.append(oldToNew[nei]) #we add the current node we are evualting to that nodes adjacency list so that we don't evaluate nodes multiple times

        return oldToNew[node] #return the head of the clone graph