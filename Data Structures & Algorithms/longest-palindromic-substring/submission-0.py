class Solution:
    def longestPalindrome(self, s: str) -> str:
        resIdx = 0#the starting value of the palindrom
        resLen = 0#the length of the palidrom

        for i in range(len(s)): #we will loop through each elmenet in the string to determien our plaindromes
            # odd length
            l, r = i, i #they both start at I, the starting point for each letter
            while l >= 0 and r < len(s) and s[l] == s[r]: #if they are within bound and equal each other then we have a palindrom
                if (r - l + 1) > resLen: #if the lenght of this is greater then any other plaindrom length we have seen before we set it as the new max
                    resIdx = l #we make the l the new starting letter of the palindrom
                    resLen = r - l + 1 #the lneght is the distance between the first and last letter    
                #we then move each pointer, l moves left, r moves right
                l -= 1
                r += 1
                #it's a while loop becuase if tehy move and create a another palindrome it can pickup on it

            #after checking the odd length ones we check the even length ones next
            # even length
            l, r = i, i + 1 #we move r to the next element, incase we are starting from teh first character in the string
            while l >= 0 and r < len(s) and s[l] == s[r]:#if they are within bounds and the l and r are the same it's a valid palindrome
                if (r - l + 1) > resLen:#if it's the largest palindrom we have seen
                    resIdx = l #set the new result id
                    resLen = r - l + 1 #mark the new result length
                #move both the pointers
                l -= 1
                r += 1

        return s[resIdx : resIdx + resLen]