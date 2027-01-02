class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        validParanethesis = { '{' : '}', '[': ']', '(': ')'}
        stack = []
        for char in s:
            if char in validParanethesis.keys():
                stack.append(char)
            else:
                if len(stack) < 1:
                    return False
                else:
                    element = stack.pop()
                    if char != validParanethesis[element]:
                        return False
        return len(stack) == 0
                