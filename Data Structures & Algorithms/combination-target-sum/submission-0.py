class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        #given a list of numbers and a target number return a list of lists
        #we can use each set of numbers as many times as we want as long as they are in a unique frequency
        #hwo can I systematically try combinations to get the final value
        #This is going to be a borderline brute force method 


        res = []#we will store our answers here to output to users at the end

        def dfs(i, cur, total):#we will use this subfunction to create our backtracking system
            if total == target:#if the total we have is equal to the target it means we have a solutoin to we add it to our solutions list and keep going
                res.append(cur.copy())
                return
            #if we are trying to add a value that puts us over the target value then we have reached a dead end as adding more numbers will only move us further from the solution
            #if the i is greater then the length of nums that means that we have tried adding every number in the list already so we have hit another deadend and need to get out of it
            if i >= len(nums) or total > target:
                return

            cur.append(nums[i])#we add the current number we are at to the curr list as this is the solution we are currently evaluating
            dfs(i, cur, total + nums[i])#we then move further down the path to see if we can get anotehr solution down that path
            cur.pop()#when we reach a dead end that recursive call will return and we will pop it to start back at a valid starting point
            #when we pop back we move up a number in the num list to evaluate if adding that number can get us closer to the solution
            dfs(i + 1, cur, total)

        dfs(0, [], 0)#our base call we will start at the first index 0, we have no current solution we are evaluating and oru total is 0 because there are no numbers in the curr yet
        return res #we return our result at the end for the users