# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #looking for cycles in a singly linked list
        #a cycle would be present is a node points backwards in the linked list to a previous node 
        #This should be done in O(n) time
        ##we can use a fast pointer and a slow pointer to identify the cycles
        #if the fast and slow pointer are on the same node then we can identify them
        #how would we pace these 2 pointers so that they will be on the same node at the same time
        ##if the fast pointer goes first then it will be able to go through the whole thing
        # if it ever is on the same node or points to the slow pointer then there is a loop 
        #if it never does then we know that there is no loop

        #we will start both the pointers at the same starting point (the head)
        slow= head
        fast = head

        while fast and fast.next:#while the fast or the node the fast points to is not NULL
            #we iterate the fast by twice as much as the slow, this makes it go double the speed and ensure it will catch slow if there is a loop
            slow = slow.next
            fast = fast.next.next

            #the reason we do twice the speed is so fast can complete 2 runs of the list in the time that slow completes one
            #this ensure it will catch up in any instance

            #if fast catches slow then we know that it's a cycle so we return true
            if slow == fast:
                return True
        #because fast went to the end and never was on the same node as slow thsi means we had no cycle and we return false
        return False
        
        