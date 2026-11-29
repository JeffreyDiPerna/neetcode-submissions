class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_list = []
        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[i] + nums[j] == target and i != j:
                    if i < j:
                        index_list.append(i)
                        index_list.append(j)
                        return index_list
                    elif j < i:
                        index_list.append(j)
                        index_list.append(i)  
                        return index_list 

        

        