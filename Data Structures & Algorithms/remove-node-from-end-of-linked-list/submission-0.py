# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #we create a dummy variable that starts at the beginning of the list
        #this will point the real beginning of the list
        #this will have it so that the left pointer points to the value we want to delete instead of being on it
        dummy = ListNode(0, head)
        left = dummy
        right = head

        #we increment right so that it has n distance between it and left, that way we can find the nth node from the left and easily remove it
        while n > 0: #we stop looping once n reaches 0
            right = right.next
            n -= 1
        #once we have the gap that we want we traverse moving both left and right
        #we iterate them both till right is NULL at the end of the list
        while right:
            left = left.next
            right = right.next
        
        #to remove the desired node we simply take out left pointer and have it point to what the remove node would have pointed at
        left.next = left.next.next
        #we return the head of the dummy (the head of the list)
        return dummy.next