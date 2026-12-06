class Solution:
    def minWindow(self, s: str, t: str) -> str:
        #base case
        if t == "": #to start if hte t string is empty return an empty string
            return ""
        #we will hold 2 hash maps
        #one will hold what we need
        #the other holds what is in our current sliding window
        countT, window = {}, {}
        #here we go throuhg each character in the t string
        for c in t:
            #we count how many of each character to determine what we need to find in the s string      
            #we use the .get function so that we either use the value already stored at c or we default it to 0 and then add 1 since we found the first of that characters type
            countT[c] = 1 + countT.get(c, 0)
        
        #here we will track the current number of requirements that have been met
        #we will need the lenght of countT because this shows how many required characters there are
        #have initlizes as 0 for the sliding window as we cannot confirm that we have any of hte required character in it yet
        have, need = 0, len(countT)
        #we initilize our result and result lenght
        #we start the result lenght at infiinity because we will update it any time we find a value of smaller length then the result length
        res, resLen = [-1, -1], float("infinity")
        #we will start out left pointer at index 0
        l = 0
        for r in range(len(s)):
            #our current element we are evaluating is on the right pointer
            c = s[r]
            #we add it to the window's hashmap
            window[c] = 1 + window.get(c, 0)
            #if the value is in T and has the same number of that character as in the t strign then we incrment the have value by 1
            if c in countT and window[c] == countT[c]:
                have += 1
            #if have == need that means that we have a valid solution
            while have == need:
                #check if the value is less than the current smallest valid solution
                if (r - l + 1) < resLen:
                    #if it's smaller update the result and the result length
                    res = [l, r]
                    resLen = r - l + 1
                #then we shorten the window from the left side until the solution is no longer valid
                window[s[l]] -= 1
                #when the window is about to shorten to become invalid
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    #reduce the haev value by 1 to display that the window will become invalid
                    have -= 1
                #move the left pointer by 1 
                l += 1
        #at the end of hte loop return the results 
        l, r = res

        #if we did not find a valid result we return the "" base case solution
        return s[l : r + 1] if resLen != float("infinity") else ""