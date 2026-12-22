class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0]) #we define how large the board is 
        path = set()#the path will be of coordinates which need to be unique as we cannot repeat words in word search, thus we make it a set

        def dfs(r, c, i): #we create a DFS fucntion to perform backtracking , we need the position in the chart (row and column) alongside the index of the letter we are currently on
            if i == len(word):#if the index is at teh end of the word we have reached the end and we can return true as we have foudn the word
                return True

            if (min(r, c) < 0 or #if the index is out of bounds, the letter is not in the word, or the letter is already in the path we return false because we know that it's not tru
                r >= ROWS or c >= COLS or
                word[i] != board[r][c] or
                (r, c) in path):
                return False
            #in the case that this is a letter that we need and want to add to our path we add it then make recursive calls to progress to the next letters
            path.add((r, c))
            #we maek 4 calls for each direction we can go (up, down, left, right), we or them because if one is correct then we have found a correct solution
            res = (dfs(r + 1, c, i + 1) or
                   dfs(r - 1, c, i + 1) or
                   dfs(r, c + 1, i + 1) or
                   dfs(r, c - 1, i + 1))
            #if they all turn out wrong we remove from the path to back track till we have a valid place to start again
            #we return this call back to whatever function called it so that it cna keep going to try new methods
            path.remove((r, c))
            #at the end we return our result of false if we didn't find anything 
            return res
        #we must brute force to try every starting position in the grid because we don't know where the first letter coudl start from
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0): #if it resturns true then we can return true as we have foudn the word
                    return True
        #if it doesn't return true we couldn't find the word so we return false
        return False