class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): #if they are different lenghts they cannot be anagrams
        #automatically return false
            return False

        count = [0] * 26 #we make a column for each element on the array for each letter
        for i in range(len(s)):
            #we find that letters number in the array and we add 1 to it
            #count is the list that tracks the letters
            #we use the ord(a) to shift the list down and get it into the range of 0-26
            #when it is seen on the s string add 1
            #when it is seen on the t string subtract 1
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1

        #in the end we check if the output is true or flase
        for val in count:
            #if any value was not 0 then it is not an annagram as the characters did not balance out
            if val != 0:
                return False
        return True