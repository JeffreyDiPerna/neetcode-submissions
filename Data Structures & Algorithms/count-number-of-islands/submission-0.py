class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # on the islands we have 4 points of connection
        #row +1, row -1, column + 1, column - 1
        ##diagonal connections don't count
        #how do we track that the islands are grouped together when their nodes are touching
        #how do we verify what is part of the same islands/has already been discovered and who can determine what is a new island
        #when we reach a node we cna add it's coordinates into our visited 
        #visited will be a set of unique coordinates
        #we will use bfs search to go through the islands
        #we can use recursive cals to make them
        #when will we increment out output
        

        
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]] #to save code we take the 4 directions we can go up down left and right
        ROWS, COLS = len(grid), len(grid[0]) #this gives us the dimensions of our grid
        islands = 0 #this will store the number of islands we have visited

        def dfs(r, c):
            #first we check if it's within the grid or has if it's a 0 (water) then we can just return as there is no further investigation taht needs to happen
            if (r < 0 or c < 0 or r >= ROWS or
                c >= COLS or grid[r][c] == "0"
            ):
                return
            #we set the value of the 1 to a 0
            grid[r][c] = "0"
            for dr, dc in directions:#tehn we travel in every direction we can go (up, down, left, and right)
                dfs(r + dr, c + dc) #this is how we apply those directions to all the recusrive calls

        #then in the main function we must use every coordinate on the grid as a starting point
        for r in range(ROWS):
            for c in range(COLS):
                #when we find a 1 we start the dfs search to find the entire island
                if grid[r][c] == "1":
                    dfs(r, c)
                    islands += 1#once the island is fully 0's we can increment the island value

        return islands #return our valeu as the end


        