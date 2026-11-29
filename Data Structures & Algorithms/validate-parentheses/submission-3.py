class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        if len(s) == 1:
            return False
        for char in s:
            if char == ']' or char == '}' or char == ')':
                if not stack:
                    return False
                #stack.pop(0)
                if (stack[-1] != "(" and char == ")") or(stack[-1] != "[" and char == "]") or (stack[-1] != "{" and char == "}"):
                    return False
                else:
                    stack.pop()    

            else:
                stack.append(char) 
        if len(stack) == 0:
            return True
        else: 
            return False                      
        