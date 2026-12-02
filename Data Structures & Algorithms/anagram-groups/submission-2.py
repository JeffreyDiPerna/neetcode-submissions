class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) #creating a hash map to store the codes for the anagrams
        for s in strs: #loop through all the elemnets in teh array
            count = [0] * 26 #create a count of elements which will uniquely identify every annagram 
            #loop through each character in the string and count them
            for c in s:
                #use ord to get their ASCII number and shift it to a range 0-25
                count[ord(c) - ord('a')] += 1
            #add the result to the hashmap
            #when words with the same code exist they are added to the hash map as well
            #we then value for the key a list and append the value to that 
            res[tuple(count)].append(s)

        #we don't need to create an array at the end we can simply return the values from the hash map and they will appear 
        return list(res.values())