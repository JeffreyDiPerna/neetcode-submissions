class Solution:
    def climbStairs(self, n: int) -> int:
        #we are given number of steps
        #we must determien numbers of ways you can traverse the steps
        #each step can be taken as a double step or a single step

        #what is the subproblem here
        #we can break down the staircase into different sections of 2
        #where we can eitehr use 1 + 1 or we can use 2

        #teh number of steps must equal the int
        #so all our addition must add up to n

        one, two = 1, 1 #one is the ways to reach the current step 2 is ways to reach the prviosu step, 
        #this is a top down solution so we start at the top of the stairs and work our way down to sue the repeated problems. 
        #two is the previous step which is one away from the final step, and at the final step not making a step is an option so the solution is also 1

        #because the problems repeat we only need the current and previous step to calculate what the next step will be as it's teh sum of the 2 steps
        for i in range(n - 1):#loop through each step you can be at
            temp = one
            one = one + two #becasue they are a culmiantion of the last 2 steps the we can just compbine them and we make two = temp as when one moves and two is the previous is needs to become what one just was
            two = temp
        #once we reach the bottom step we return 1 as it will be the top step
        return one
        