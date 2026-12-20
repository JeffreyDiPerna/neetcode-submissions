class TrieNode:
    def __init__(self): #we create a data structure for the nodes in the trie
        self.children = {} #we create a hash map for the children, because it can only have 1 child per letter a hashmap works because it can't have duplicated keys
        self.endOfWord = False #we use the end of word attribute to signifie when the character is at the end of the word

class PrefixTree:
    def __init__(self):
        #because we have created the data structure we can call it to create a bkank node and initilize the trie
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        #when inserting the word into the trie we wil check at each letter if it's already in the trie, we want to reuse letters when we can to ensure maximum space efficiency for our solution
        cur = self.root #we start at the root(this is an empty node)
        for c in word: #we loop thorugh each letter in the word
            if c not in cur.children: #if the letter is not in the nodes children that means it's not in the tree
                cur.children[c] = TrieNode() #we create a child node for that letter to add it to the tree
            cur = cur.children[c] #if it's already in the tree then we move on to the next letter
        cur.endOfWord = True #once we reach the last letter we mark it as the end of the word

    def search(self, word: str) -> bool:
        #in search we start at the empty node at the top of the tree a
        cur = self.root
        for c in word: #evaluate one letter at the time thorugh the serach word
            if c not in cur.children: #if the letter is not in the nodes children that means it's not in the trie so we return false
                return False
            cur = cur.children[c] #if it's in the trie we move on to the next letter
        #once we reach the end and have found each letter to be in the tree at each nodes children we return the end of word value, if the word was inserted it will return true, if those letters happen to be the prefix of another word it will return false
        return cur.endOfWord

    def startsWith(self, prefix: str) -> bool:
        #same approach of starting from the root empty node and checking each letter as the childrne of the currently evaluated node
        cur = self.root
        for c in prefix:
            #if the character is not in the nodes children there is no word with that prefix
            if c not in cur.children:
                return False
            #move to teh next node to evaluate it
            cur = cur.children[c]
        #if we reach the end of hte search and were able to find all the letters as node children then our prefix is true
        return True