class Solution:
    def numDecodings(self, s: str) -> int:
        dp = dp2 = 0#we initilaize our current pointer and 2 index further as 0
        dp1 = 1 #we initilaize the 1 index infront as 1 because if we reach the end of the strnig that's one correct solution
        for i in range(len(s) - 1, -1, -1):
            if s[i] == "0": #if the string starts at 0 it's invalid so we return 0 combinations
                dp = 0
            else:
                dp = dp1 #we can progress forward to the next value if we can
            if i + 1 < len(s) and (s[i] == "1" or
               s[i] == "2" and s[i + 1] in "0123456"
            ):#if the current index is either a 1 or a 2 adn the 2 is followed by  0-6 taht means the value is between 10-26 so we can evaluate it in 2 ways
                dp += dp2
            dp, dp1, dp2 = 0, dp, dp1 #we shift the 3 variable slidign window over by 1 
        return dp1