class Solution:

    def encode(self, strs: List[str]) -> str: #Machine 1
        res = [] #array that holds our result

        #loop through each element in the array
        for s in strs:
            #this gives us the length of each item in the string
            res.append(str(len(s)))
            #we place a hashtag in between each element in the string 
            res.append("#")
            #then we place the value of the item in that string
            res.append(s)
        #in the end we return these together as one string and one element
        #there is no spaces between these elements    
        return "".join(res)

    def decode(self, s: str) -> List[str]:#Machine 2
        res = [] #this holds our result
        i = 0 #start us off at index 0
        # We do less than the lenght of the string so that the while loop only ends when we reach the end

        while i < len(s):
            #use a sliding window with j to create a window for each element to decode
            j = i
            while s[j] != '#': #if it does not show us the # that we want we keep iterating
                j += 1 # iterate till we find the # 
            length = int(s[i:j]) # we must convert the string number into an integer
            #we advance the I pointer past the j pointer
            i = j + 1
            #lenght is the length of the word we just decoded so we use it to jump past a word into the next word
            j = i + length
            #here we save the word since i is at the beginning of the word
            #and we used J to jump to the end of the word
            res.append(s[i:j])
            #we set I to equal j to restart the process for the next word in the code
            i = j
        #return our final result to the user
        return res