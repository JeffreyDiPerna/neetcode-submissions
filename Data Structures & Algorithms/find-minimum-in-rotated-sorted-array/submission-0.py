class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        Min = nums[0]

        for i in range(len(nums)):
            if nums[i] < Min: 
                Min = nums[i]

        return Min


