class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in tokens:
            if i == "+" or i == "-" or i == "*" or i == "/":
                var1=stack.pop()
                var2=stack.pop()
                if i == "+":
                    stack.append(var2 + var1)
                elif i == "-":
                    stack.append(var2 - var1)
                elif i == "/":
                    stack.append(int(var2/var1))
                elif i == "*": 
                    stack.append(var2*var1)


            else:
                stack.append(int(i))

        return stack[-1]