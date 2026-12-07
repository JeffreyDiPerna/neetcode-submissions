# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        #we are given 2 lists: list1 and list2
        #we start at the heads of both the sorted lists
        #we will compare the values of both the sorted lists, whichever is lower we add that to the sorted list
        #we will return the final node when both are null
        #how will we know when both are done, 
        #we will reach a point when one of the lists is NULL so we are only returning values of the other list
        #when we reach the ending of that list that will be the end of the problem
        #first we create a dummy pointer 
        dummy = node = ListNode()
        #tthis will point to the first value that's added to the merged list

        #we loop through while list1 and list2 still have values in them
        while list1 and list2:
            #if the value in list2 is greater we add the value from list1
            if list1.val < list2.val:
                #the next value is list1 so we point to it
                node.next = list1
                #we point to the rest of list1 values
                list1 = list1.next

            else:
                #we set the next value in the list to be the node 2 value
                node.next = list2
                #the rest of the list will be the node 2 values
                list2 = list2.next
            #we move up node so that it can evaluate the next merged node
            node = node.next
        #when either list 1 or list 2 is NULL we simply add the rest of the remaining list to the end of the merged list
        node.next = list1 or list2
        #we return the tail of the merged list which is the next of the dummy variable at the beginning
        return dummy.next
        


                  
