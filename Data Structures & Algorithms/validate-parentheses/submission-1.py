class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matches = {")":"(", "]":"[", "}":"{"}

        for char in s:
            if char in matches:
                # closing bracket
                if stack and stack[-1] == matches[char]:
                    stack.pop()
                else:
                    return False
            else:
                # opening bracket → push to stack
                stack.append(char)

        return len(stack) == 0
        
        