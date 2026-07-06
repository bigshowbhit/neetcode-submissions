class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []
        # as the question is of reversal - we will use stack
        for char in tokens:

            if char == "+":
                stack.append(stack.pop() + stack.pop())
            elif char == "-":
                secondNumber = stack.pop()
                firstNumber = stack.pop()
                stack.append(firstNumber - secondNumber)

            elif char == "*":
                stack.append(stack.pop() * stack.pop())
            elif char == "/":
                secondNumber = stack.pop()
                firstNumber = stack.pop()
                stack.append(int(firstNumber / secondNumber))
            else:
                stack.append(int(char))
        return stack[-1]

        