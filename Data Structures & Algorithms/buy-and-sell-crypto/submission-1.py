class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #find the max and the minimum to determine which is the best time to buy
        #for dynamic windows use variables as the indexes
        #the variables are easier to work with and can be used in while loops   
        
        #sell must always come before buy 
        buy = 0
        sell = 1
        best = 0

        while sell < len(prices):
            if prices[sell] > prices[buy]: 
                curr = prices[sell] - prices[buy]
                best = max(best, curr)
                sell = sell + 1

            else: 
                buy = sell
                sell = sell + 1     

        return best        

        
