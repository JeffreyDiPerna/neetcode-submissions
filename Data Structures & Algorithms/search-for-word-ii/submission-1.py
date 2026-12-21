class TrieNode:
    def __init__(self): #initiliaze the true
        self.children = {}
        self.isWord = False

    def addWord(self, word): #create a function to add words to the trie
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.isWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode() #we start with our default empty rooot
        for w in words: #we add each word in the words list to populat the trie
            root.addWord(w)

        ROWS, COLS = len(board), len(board[0])#these will track our position on the board
        res, visit = set(), set() #these will hold what our answers are and where we have visited
        #it's importnat to track wheree we visit because we cannot use a character twice in for 2 different words in the word search

        def dfs(r, c, node, word):
            #base case if were out of bounds, or the letter is not in the children
            if (r < 0 or c < 0 or r >= ROWS or
                c >= COLS or (r, c) in visit or
                board[r][c] not in node.children
            ):
                return
            #if the letter does exist in the children we add it to visited
            visit.add((r, c))
            #we move out current node to that letter
            node = node.children[board[r][c]]
            #we add that lettter to our current word that we are constructing, we do this to add it to our result in teh end
            word += board[r][c]
            #if the letter is marked as end of word then we can add that word to our results
            if node.isWord:
                res.add(word)

            #if the word is not the end we will check all it's neighboring letters up down left and right, this is why we make 4 recursive calls for each direction
            dfs(r + 1, c, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)
            #once we have checked all 4 direction if there is nothign left nad they all just return that means we have reached the end of a word, and we will remove the visited path so the next word can be searched
            visit.remove((r, c)) #backtracking
        #we run this check from every starting letter in every row/columns position
        for r in range(ROWS):
            for c in range(COLS):

                dfs(r, c, root, "")#the intial word is a blank string becuase we haven't added any letters in it yet

        return list(res)