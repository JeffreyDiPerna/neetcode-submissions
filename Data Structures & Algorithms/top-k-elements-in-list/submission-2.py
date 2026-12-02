class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {} #hash map to track the counts for all numbers
        freq = [[] for i in range(len(nums) + 1)] #this holds the possible frequency for every numbers maxing out at the length + 1 because the first index is 0
        
        #we loop thorugh every element in the list
        for num in nums:
            #we add one to that numbers count, if that number doesn't exist it's added to that
            count[num] = 1 + count.get(num, 0)
            #once we are done counting the number we add it's count into the hash map
        for num, cnt in count.items():
            freq[cnt].append(num) #we insert that number at the index of the frequency if there were 5 1's we would insert a 1 at index 5

        #initilize the result array
        res = []
        #loop through the freqeuncy array backward -1 starting position, 0 ending position, going by -1 in position every time
        for i in range(len(freq) - 1, 0, -1):
            #evaluate every number in frequency with a number attached to it
            for num in freq[i]:
                #append to the results
                res.append(num)
                #once the lenght of the results matches K we can return it
                if len(res) == k:
                    return res