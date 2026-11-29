class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #need to maxmize height and width
        #width equals j - i
        #height equals the height of the smallest bar
        #2 pointers
        #pointers i and j
        #must solve in one pass for O(n)
        #let's think about removing heights when not needed anymore
        #considering a hash table
        #map each value to their index number 
        # we can start the 2 pointers at other ends of the chart and slowly move in 
        #area would be j- i for the width and min (height[i], height[j]) for the height

        result = 0 #initialize max height to zero
        #code is too inefficient to be a reasonable solution
        #how can we get this into O(n)
        width = 0
        height = 0
        left = 0
        right = len(heights) - 1

        while left < right: 
            width = right - left
            height = min(heights[left], heights[right])
            area = width * height
            result = max(result, area)


            if heights[left] < heights[right]:
                left = left + 1
            else: 
                right = right - 1

        return result

