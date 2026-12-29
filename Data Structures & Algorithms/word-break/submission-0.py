class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        #outside of brute force I have no idea how to solve this
        #take the length of each element of the word dictionary that your are considering to see if it matches with that length once that length is determiend then you can move the unknwon length starting at teh next character

        #start with a while statement while that we have not reached the end of the string
        #we then at teh first letter try 
        
        dp = [False] * (len(s) + 1) #we create an array of values for dp of ever index value to see if we cna start a string break at that point
        dp[len(s)] = True #meaning an empty suffix would fit in

        for i in range(len(s) - 1, -1, -1): #we loop backward starting form the end character
            for w in wordDict: #we check every word in the dictionary
                if (i + len(w)) <= len(s) and s[i : i + len(w)] == w: #if the word can start at the index and not gover over the length and has the matching characters for the length of that word then it's a local solution
                    dp[i] = dp[i + len(w)] #we make that the new answer for that indexes dynamic programming solution
                if dp[i]: #if that value has a dp solution you can move on to the next letter in the word
                    break



        return dp[0]#we start at dp[0] if it's correct it's values will take you to other indexes such as seen in this line: dp[i] = dp[i + len(w)]
        #when the value si correct dp will take the variable to dp[len[s]] which is true and then giving that result to the user