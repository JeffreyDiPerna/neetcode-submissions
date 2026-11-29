# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # we can use a 2 pointer methodology here
        # the left pointer holds the resting element that does not get moved
        # the right pointer goes and gets the moving element that 
        # we will use a temp to hold the pointer that is supposed to go after the current one

        l = head
        r = head

        while l.next and l.next.next:  # fix: ensure safety for short lists
            r = l.next

            while r.next:
                rTrail = r  #infinite loop here, how do we fix, caused by looping as it would point to a moved node
                r = r.next  # here we reach the item we want to move
                

            rTrail.next = None #so the tail no longer points to the moved no
            temp = l.next  # temporary variable
            l.next = r  # set l to point to r
            r.next = temp  # set r to point to the temp variable
            

            l = l.next.next  # increment past the last 2 items

        return None




        