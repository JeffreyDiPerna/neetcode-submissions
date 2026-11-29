class Solution:
    #here we check if the users array has duplicates
    def hasDuplicate(self, nums: List[int]) -> bool:
        contains= []
        duplicates = []
        for i in range(len(nums)):
            if nums[i] in contains:
                return True
            elif nums[i] not in contains:
                contains.append(nums[i])
        
        return False

