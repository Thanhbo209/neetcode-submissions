class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {
            "}": "{",
            ")": "(",
            "]": "[",
        }

        stack = []

        for bracket in s:
            if bracket in brackets:
                if not stack or brackets[bracket] != stack.pop():
                    return False
            else:
                stack.append(bracket)
                    

        return not stack