class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.word = True

    def search(self, word: str) -> bool: #
        #we create a depth first search funciton to recursivley search to account for the . cases
        def dfs(j, root):
            #we start at the root
            cur = root
            #we loop from the starting point j all the way till the end of the word, j initially starts at 0 in the main call, we use it for handling the . cases
            for i in range(j, len(word)):
                #we update our current value
                c = word[i]
                if c == ".":
                    #if it's a . value we need to check the children of the children to see if they're matching
                    for child in cur.children.values():
                        #we run dfs on the next letter after the . to see if it has a valid path with the remainder letter, we check through all potential 26 children to see if there is a valid path after the .
                        if dfs(i + 1, child): #if we get a true value then we are done and we return true
                            return True
                        #if we can't find anythigng after our search we return False
                    return False
                else:
                    #if it's not a . value we can check if that letter were evaluating is in the nodes childrne
                    if c not in cur.children: #if not return false
                        return False
                    #if it is we traverse to that child and continue evaluating the next letters in the word
                    cur = cur.children[c]
            #we return cur.word because if we reach the end and there is no more letters and the word variable is set to True that shows that we have successfully found the correct word
            return cur.word
        #we start the recursive call here
        return dfs(0, self.root)