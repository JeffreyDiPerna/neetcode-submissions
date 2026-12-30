class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        #we need to find the starting and ending point
        #this reminds me of best time to buy a stock, we can have a left and right pointer
        #the right pointer progresses holding a subsequence value, when it finds a value it will add it to the sequence count, if the value is finds is less then the minimum value then they move it to that start point and they start it again
        #what is the subproblem 
        
        LIS = [1] * len(nums) #we create a cache, in this instance it's just an array showing the max subsequence length we can get starting at that poisiotn in the array
        #it's 1 because it can be a single element sequence

        for i in range(len(nums) - 1, -1, -1):#we will loop backward starting at the end of the array first and then moving backward, because our subsequence can only be from left ot right we can solve smaller subsequences to recycles their solutions for a dynamic programming solution
            for j in range(i + 1, len(nums)): #at every index we loop it to the end of the array to see the max subsequence that can be achieved from that value
                if nums[i] < nums[j]: #if the number we are currently evaluating is greater then the starting point index we can increate the max length subsequence by 1
                    LIS[i] = max(LIS[i], 1 + LIS[j])#here we cna attach the current index on to another subsequence to extend it if it's the max solution, we also compare it to the current max subsequence we have for that starting point
        return max(LIS) #return the max number thart will give the user the max subsequence length