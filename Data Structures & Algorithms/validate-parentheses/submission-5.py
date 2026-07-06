class Solution:
    def isValid(self, s: str) -> bool:


        # as order has to be checked so we will use the stack here as Lifo principle/Last In First Out
        # That means that the element last added has to be removed first time. Think stack as stack of plates - last in is the first out
        # python uses list for stacks natively.
        # 

        stack = []
        pairs = {')':'(', '}':'{', ']':'['} # key is the closed brackets.

        for char in s:
            if char in pairs:
                if stack and stack[-1] == pairs[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        return len(stack)==0


        # stack = []
        # matches = {")":"(", "]":"[", "}":"{"}

        # for char in s:
        #     if char in matches:
        #         # closing bracket
        #         if stack and stack[-1] == matches[char]:
        #             stack.pop()
        #         else:
        #             return False
        #     else:
        #         # opening bracket → push to stack
        #         stack.append(char)

        # return len(stack) == 0
        
        