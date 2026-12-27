class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for thing in tokens:
            if thing == "+":
                num1, num2 = stack.pop(), stack.pop()
                stack.append(num1 + num2)
            elif thing == "-":
                num1, num2 = stack.pop(), stack.pop()
                stack.append(num2 - num1)
            elif thing =="/":
                num1, num2 = stack.pop(), stack.pop()
                stack.append(int(num2 / num1))
            elif thing == "*":
                num1, num2 = stack.pop(), stack.pop()
                stack.append(num1 * num2)
            else:
                stack.append(int(thing)) 
        return stack[0]
