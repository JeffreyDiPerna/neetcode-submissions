class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #loop through the array and if that number is at that array return the target
        #else return -1

        found = False

        for i in range(len(nums)): 
            if nums[i] == target: 
                found = True
                return i

        if found == False: 
            return -1        