class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}  #here we map the value to the index of the where it is in the array

        #this gives us both the value and index when we loop through
        #the enumerate key word wraps the value and index together
        for i, n in enumerate(nums): #iterate through all theindexes and values
            #we use the i = target - j so that we only need to look for one number
            diff = target - n
            #if difference is already in the map that means those 2 values are a match 
            if diff in prevMap:
                #we return the indices of those 2 values
                return [prevMap[diff], i]
            #if the difference is not in the map add this value as the key and the index as the value within the has map
            prevMap[n] = i