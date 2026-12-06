# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        #we setup our curret and prevous pointers
        prev, curr = None, head
        #previous starts at none since the head doesn't point to anyting
        #while our current is not NULL (until we reach the end of the linked list)
        while curr:
            #we create a temp variabel to hold curr.next since we need to traverse to it 
            #and we will be moving the curr pointer so this allows us to travers to it
            temp = curr.next
            #we move the pointer to be the previous
            curr.next = prev
            #we then move the previous pointer to be the current's position
            prev = curr
            #our current moves to teh next element in the linked list using the temporary variable 
            curr = temp
        #at the end we return the head which will be the prev pointer when the current pointer is null
        return prev
        



