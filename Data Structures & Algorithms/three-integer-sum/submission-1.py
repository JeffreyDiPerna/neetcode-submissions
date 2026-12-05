class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = [] #this is where we store the results
        nums.sort() #we sort the array of numbers to make it easier to iterate 

        #for i, a gets us the index i and the value a
        for i, a in enumerate(nums):
            #if there are only positive numbers then a triplet is not possible 
            if a > 0:
                #we break and return an empty array as the result
                break

            if i > 0 and a == nums[i - 1]: 
                # if the value is not the first value and it's the same as the previous value we skip that value
                #this stops us from using duplicate values
                continue

            #create a 2 pointer solution to solve 2 sum in the positive section of the array
            #we set left and right pointer, the right pointer goes to the very end
            l, r = i + 1, len(nums) - 1
            #loop until the left and right pointers intersect on the same index
            while l < r:
                #a is our negative value, we check they're sum
                threeSum = a + nums[l] + nums[r]
                #if the sum is too large we reduce the value of the right on and move it left
                if threeSum > 0:
                    r -= 1
                #if the value si too small we move the left pointer to the right to increase it
                elif threeSum < 0:
                    l += 1
                #if the value is 0 we add it to the results list
                else:
                    res.append([a, nums[l], nums[r]])
                    #we move the left pointer and right pointer to avoid any duplicates
                    l += 1
                    r -= 1
                    #if there is a duplicate value on the left pointer and it's not intersecting the right pointer we iterate the left pointer again
                    while nums[l] == nums[l - 1] and l < r:
                        #iterate to avoid duplication
                        l += 1
        #give the answer at the end
        return res