class Solution:
    def isValid(self, s: str) -> bool:

        stack = [] # first we initilize a stack 

        #here we create a hashmap that links each closing bracket to an opening bracked 
        closeToOpen = { ")" : "(", "]" : "[", "}" : "{" } 

        #we iterate through each element in the stack 
        for c in s:
            #if the element is one of the closing parenthese we check if there is an opening one that comes before it 
            if c in closeToOpen:
                #while the stack is not empty since we cannot add a closing paranthese to an empty stack
                #and checke if the top item on the stack is the matching value of where the key for that hash map is the closing paranthese 
                if stack and stack[-1] == closeToOpen[c]:
                    #pop the stack since they match and they make a complete paranthese
                    stack.pop()
                else:
                    #if they don't the paranthese is incorrect and this is an invalid paranthese 
                    return False
            else:
                #if it's an open paranthese we simply add it to the stack
                stack.append(c)
        #if the stack is empty at the end then all the paranthese found a match and we mark it as true, if there are still values left then it means the answer is false
        return True if not stack else False