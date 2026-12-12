# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        #we have a list of lists we must return one linked list
    
        #the lists are in ascending order and they are already sorted
        #we only need to compare the first elements of the lists
        #we don't know how many sublists there are 

        #the comparison needs to be made between 2 numbers because I cannot compare amoungst all digits as it would not be efficient enough 

        #this will handle the edge cases if there are empty lists or there are no sublists
        if not lists or len(lists) == 0: 
            #we can simply return nothtin in these instances
            return None

        #here we will split the lists into pairs of lists to divide and conquer
        while len(lists) > 1: #while we still have lists in the list of lists
            mergedLists = [] #this will be a temp variable to hold the lists that have been merged that are going to be merged into other ones
            for i in range(0, len(lists), 2): #we will loop through the list of lists, we iterate by 2 because we are collecting pairs of lists to compare for divide and conquer
                l1 = lists[i] #first list is index i
                l2 = lists[i + 1] if (i + 1) < len(lists) else None #the second index is i + 1 but if that is out of bounds then it will be none and we will merge a NULL list with a none NULL list. this is for odd numbered length of lists
                mergedLists.append(self.mergeList(l1, l2)) #this is out fucntion to merge the lsits
            lists = mergedLists #this will be our variable that holds our current merged lists
            #we will return the head of that finally merged list
        return lists[0]


    #this is out fucntion to merge the lists
    def mergeList(self, l1, l2):
        #we start with a dummy node because we don't know what the started value will be
        dummy = ListNode()
        tail = dummy
        #while both lists have values still in them
        while l1 and l2:
            #if the list2 value is greater we add the list1 value to the merged list
            if l1.val < l2.val:
                tail.next = l1 #tail points to the list1 value
                l1 = l1.next #we advance list1 to the next value
            else:#if the list2 value is the same or smaller
                tail.next = l2 #point the tail at list2 value
                l2 = l2.next#update the list2 to move to the next value in the list
            tail = tail.next #advance tail to point to the newly added node
        
        if l1:#if list1 still has nodes left after list2 has run out
            tail.next = l1 #we just add the rest of list1 on to the end
        #if list2 is the one left we do the same thing and add the rest of it on to the list
        if l2:
            tail.next = l2
        #we return teh head (the dummy node)
        return dummy.next

        