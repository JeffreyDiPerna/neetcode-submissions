class Solution:
    def rob(self, nums: List[int]) -> int:

        return max(nums[0], self.helper(nums[1:]), self.helper(nums[:-1]))#3 possible situations, there is only 1 hosue so we return it, we return the helper that includes the last house and skips the first hosue, or we return the helper that skips the last house and uses the first house

        #previous solution for robbers 1
        #what is instead of starting from each element we did element index - 1
        #that way we could evalaute the end of the list element with index -1
        #how do we do this for our rob variables 

        #we reuse the robber one solution
    def helper(self, nums):
        rob1 = 0
        rob2 = 0
        for n in nums:

            temp = max(n + rob1, rob2)
            rob1 = rob2
            rob2 = temp

        
        return rob2
        