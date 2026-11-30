class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for tk in tokens:
            if tk == "+":
                stack.append(stack.pop() + stack.pop())
            elif tk == "-":
                b, a = stack.pop(), stack.pop()
                stack.append(a - b)
            elif tk == "*":
                stack.append(stack.pop() * stack.pop())
            elif tk == "/":
                b, a = stack.pop(), stack.pop()
                stack.append(int(a/b))
            else:
                stack.append(int(tk))

        return stack[0]