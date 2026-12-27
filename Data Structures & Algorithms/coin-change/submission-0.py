class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #output the number of coins in teh minimum case
        #first it's optimal to sort teh values first
        #we will sort them with the largest value coins first

        

        #what is the subproblems
        #bruet force 
        #make the tree and then we use the one that is the highest level as the answer
        #10 -> 15X, 20X , 11 -> 12
        #5 -> 10, 6, 
        

        dp = [amount + 1] * (amount + 1) #we initialize an array that will hodl our subproblem which is how to get to each coin value
        dp[0] = 0 #we initialize the value 0 to be 0 
        #there are no coins at value 0 so obviously you can get that in 0 coins

        for a in range(1, amount + 1): # we loop through all the possible amounts
            for c in coins: #loop through all the possible coins
                if a - c >= 0: #if we subtract that coin from teh amount and we don't go over the amount, then it can bea. minimum solution for a value in the dp array
                    dp[a] = min(dp[a], 1 + dp[a - c]) #we check if it's a minimum solution
                    #we use 1 + dp[a-c] because we are addinga coin to that solutio
        return dp[amount] if dp[amount] != amount + 1 else -1 #at the end once we have computed all of them we retunr the minimum amount for the targeted amonut, if we were unable to reach it we return -1 to indicate the coins that were given cannot add up to the target amount