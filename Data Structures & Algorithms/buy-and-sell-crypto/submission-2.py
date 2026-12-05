class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #we choose a single day to buy
        #and a different day to sell
        #we can choose not to buy

        #we will hold a variable called profit
        #profit will track the difference between the buy and sell
        #how do we determine how we change the sliding window 

        #if we have 2 indices buy and sell
        #we want the lowest number for buy and the highest number for sell
        #sell must come after buy
        #we split the array into the buy side and the sell side
        #buy will stay on the smallest value left of the sell 
        
        #how do we keep track of how that happens 
        #we will start them both at 
        res = 0

        #we will start them both at indices 0 and 1
        buy = 0
        sell = 1

        #the loop ends once sell reaches the end of the list

        while sell < len(prices):  #this would mean we have gone past the array length
        #since array index start at 0

            profit = prices[sell] - prices[buy]
            #the profit is the sell price minus the purchase price

            res = max(profit, res) #check if it's better than the highest profit found so far

            if prices[sell] < prices[buy]: # if we are in the negative we are at the wrong starting point
                #buy at the selling point
                buy = sell
                #increment sell by 1 since we cannot sell the same day
                sell = sell + 1 

            else: 
                sell = sell + 1 #otherwise we increment sell and check a new selling day

        return res



        
