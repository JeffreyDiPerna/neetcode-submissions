class Solution:
    def countSubstrings(self, s: str) -> int:
        #we can use a similair structure to the longest palindrome substring except we can just instead of marking the largest everytime we find a string we can just add it from tehre
        #since every letter by itself is a palindrome

        res = 0 #we initialize this value to 0

        #there are 2 kinds of palindromes the odd and even length
        #we will check for each character at the center of the plindrome
        
        for i in range(len(s)):#loop throughh each value in the string, we check that every value can be the middle point of a palindrome
            #intialilzing the left and right point of the palindrome
            l = i
            r = i
            #check odd lengths first
            #if we are inbounds and the ends are both teh same we have a palindrome
            while l >= 0 and r < len(s) and s[l] == s[r]:
                res = res + 1 #increment our result

                #move the ends to widen the palindrome
                l = l - 1
                r = r + 1
                #then the loop will check again if there is another palindrome
                #because we are checking the ends of the plaindrome at each point we can extend our already knowing that the inner letter in the plaindrome have been checked
            
            #check the even length palindromes
            #we have to move r to the right by 1 so that the palindrome has an even number of values
            l = i
            r = i + 1
            while l >=0 and r < len(s) and s[l] == s[r]:#if the ends are inbounds and the same
                res = res + 1 #when we find a plaindrome we increment our result
                #move l left and r right
                l = l - 1
                r = r + 1
            
        return res#return our final result





