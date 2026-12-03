class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        #start by creating a set so that it removes all duplicates form the list
        numSet = set(nums)
        #this will track the longest value
        longest = 0
        #loop through all the bumberes in the num set
        for num in numSet:
            #if num -1 is not in the set this means that this is a new set 
            if (num - 1) not in numSet:
                #because it's a new set we make the length 1
                length = 1
                #while we can find elements of num + length that means there are more elements that fit into the set
                while (num + length) in numSet:
                    #because they fit in the set we increase the length
                    length += 1
                #when we get to the end of the set we check if it is the longest one we have foud so far
                longest = max(length, longest)
        #return the longest one
        return longest