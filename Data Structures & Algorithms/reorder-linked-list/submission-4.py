# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #we can have 2 pointers
        #we will start one at the beginning
        #and one will start at the end
        #the pointers will move and keep pointing at each other
        #the poisition 0, n-1, 1, n-2, 2
        #we will use a temp variable to handle the switching between items
        #when we move the back variable we will send it all the way to the end

        #how will we know when we are done
        #we will be done when front.next

        #intiilize the slow and fast pointers
        slow = head
        fast = head.next

        #while we have elements ahead of the fast pointer
        while fast and fast.next:
            #we iterate the slow at half the speed of the fast
            #slow will split the middle of the array into 2
            slow = slow.next
            fast= fast.next.next


        second = slow.next #this is the starting point of the second half of the array
        prev = slow.next = None #this stops the end of the first half from pointing to anything

        while second: #here we reverse the order of the second half so we can iterate through one by one allowign us to reach O(n) time
            #we create a temp variable for the next value as we are moving the pointer
            tmp = second.next
            #we then set the next to be the previous so it points backward
            second.next = prev
            #we assignt second to be the temp variable to it can move throguh this half of the list and reach teh end without getting stuck
            prev = second
            second = tmp #this moves seocnd ot the next value
        #set 2 pointers first starts at the beginning of the linked list second starts at teh end
        first, second = head, prev
        #while second is not null we will loop through each one by one
        while second:
            #first we make temps for the first and second as we will chagne what they point to 
            tmp1, tmp2 = first.next, second.next
            #we reassign first and seconds to point to their new values, we assign first ot point to second
            first.next = second
            #we assign second to point to what first would point to (out tmp1)
            second.next = tmp1
            #first and second are then placed as the 2 temps to move them forward in their respective directions
            first, second = tmp1, tmp2

        
