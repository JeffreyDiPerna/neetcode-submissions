class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #we choose 2 bars as the container 
        #the height is the size of the smaller of the 2 bars
        #the width is the distance between the 2 indices 

        #because we have 2 bars as the height we can use 2 pointers 
        #these 2 pointers will move 

        #we will have a max value that calculates the output of each container size
        #we will track if the current size is greater than the max size
        # we will return the max size 
        #because the smaller of the 2 bars is the restrictive bar, we will iterate the smaller one 

        #we will have 2 pointers left and right that start on either end of the array

        most = 0 #initialize max to equal 0
        #first start with a base case
        #we setup our 2 pointer system to start on opposite ends of the array
        l = 0
        r = len(heights) - 1

        while l < r: #while left pointer is to the left of the right pointer 
            #we take the minimum of the 2 heights times the distance between the 2 bars
            #this gives us the capacity of the tank
            res = min(heights[l], heights[r]) * (r - l)
            #compare the current container to the largest container we have seen so far
            most = max(most, res)

            #we move the smaller of the 2 heights closer in
            if heights[l] < heights[r]: 
                l = l + 1
            else: 
                r = r - 1
        
        #when we are done we will return the answer
        return most



