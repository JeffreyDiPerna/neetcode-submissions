class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        maxSub = nums[0] #starting max sub array
        #this covers array that are just one element
        curSum = 0 #this will hold hte current sum that we are looking at 
        #we are going to compares them 

        for n in nums: #we will loop through every element in the array

            #this is used to evalue the previous element and adding it to the sub array
            if curSum < 0: # if the value is negative that means it reduces the sub array value
            #by setting it to 0 we close the sub array if the value goes negative and we start a new one
                curSum = 0 

            curSum += n #here we add the previous elelment into the sub array
            #this is the sum that we are gonig to compare to find our new sum

            #we evaluate
            #we compare is the sub array is larger with or without the number
            #if it's larger it becomes the new max sub array 
            #if not we keep the same max sub array value
            maxSub = max(maxSub, curSum)

        return maxSub