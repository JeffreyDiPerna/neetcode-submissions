class Solution:
    def rob(self, nums: List[int]) -> int:
        #input a list of numbers, output a number of max money that can be stolen

        #there are blocks of 3 in this diagram, because most houses have a left and right neighbour we can evaluate them in terms of 3 houses
        #what is the subproblem
        #we only need to evalute 3 homes at a time to see if this is the best house to rob
        #once we find that then we can move on to the next one


        #we will loop through only evaluating 2 check weather we should rob this house or we should rob the one to the left of it
        
        rob1, rob2 = 0, 0 #we will use these 2 variables to track them, rob2 will be the prev value adn rob1 will be the current value

        for num in nums: #we loop through the array to check each house
            temp = max(num + rob1, rob2) #our current best option would be to rob the current house or to skip the teh current house,if we rob the current house we cannot rob the one behind it, so we find the max of the current value + the best rob score we have so far or teh best rob score that includes robbing the house behind
            #then we must progress through the array
            rob1 = rob2 #we move rob1 forward to make it equal to rob2
            rob2 = temp #we set rob2 to equal temp as our current best option that we have foudn
        return rob2 #rob 2 because it equals temps at the end of the loop will always give us our max best option for the final house robbing setup
        