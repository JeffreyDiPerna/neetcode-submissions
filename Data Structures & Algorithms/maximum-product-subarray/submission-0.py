class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        #a subarray needs to be continous sequence of numbers in the array
        #return the integer value of the result
        #what is the subproblem
        #we will have 2 pointers L and R
        #the subproblem is what is the optimal movement of the subarray bounds to maximize the produce of the subarray
        

        res = max(nums) #we initialize our result value at our starting value, we cannot set it to 0 in the case we have only [-1] in the arrays
        curMin, curMax = 1, 1 #we set our max and min to 1 so that it will easilt change based on the values we have

        for num in nums: #loop through each value in the array
            tmp = curMax * num #we store the current max multiplied by the number we are evaluating, we do this because we change the value in the line below, which is then used to evaluate curmin using the new line, we need to store this value to that curMax and curMin are evaluated using the same values
            curMax = max(num * curMax, num * curMin, num)#we check if hte current min times num is the new current max for the case of minimum numbers as we can have -5 *-5 = 25 and coudl give us a new max
            curMin = min(tmp, num * curMin, num) #update our new minimum value
            
            res = max(res, curMax)#we evaluate if our current best result is better then our current max, if it is we update it
        return res #return our final answer
        