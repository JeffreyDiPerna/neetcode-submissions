class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #start by creating the resulting list the same length as the nums list
        #we intilize them to all be one so we can multiply them by the nums in the list
        res = [1] * (len(nums))

        #we default the prefix value to 1 
        prefix = 1
        #we loop through the nums list starting at the beginning 
        for i in range(len(nums)):
            #we set the result to equal the prefix (it needs to be 1 index behind) because it's the prefix 
            #set the result to be the prefix
            #we also preset to 1 as the first prefix is a 1 as there is no number to multiply it by 
            res[i] = prefix
            #update for the next index prefix by multiplying it by the number at the same index
            prefix *= nums[i]

        #auto set postfix to start at 1 for the first postfix
        postfix = 1
        #loops starts at -1 goes until -1 (last element visited is 0 and index is -1 each step)

        for i in range(len(nums) - 1, -1, -1):
            #the result multiplies the postfix to get all the numbers excluding the number at that index
            res[i] *= postfix
            #update the postfix so that it includes the number at this index
            postfix *= nums[i]

        #return the resulting output array at the end
        return res