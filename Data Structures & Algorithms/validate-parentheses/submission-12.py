class Solution:
    def isValid(self, s: str) -> bool:

        stack = [] #[ ( ]
        mydict = {"{" : "}", "(":")", "[" : "]"}

        for char in s:
            if char in mydict: #opened
                stack.append(char)
            elif not stack or mydict[stack.pop()] != char: #char is closed
                return False
            
        return len(stack) == 0
        