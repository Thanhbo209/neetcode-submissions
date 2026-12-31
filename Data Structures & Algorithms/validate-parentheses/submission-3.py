class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 0:
            return True

        brackets = {
            "}": "{",
            ")": "(",
            "]": "[",
        }

        stack = []

        for bracket in s:
            if bracket not in brackets:
                stack.append(bracket)

            else:
                if not stack or brackets[bracket] != stack.pop():
                    return False
                    
        return not stack