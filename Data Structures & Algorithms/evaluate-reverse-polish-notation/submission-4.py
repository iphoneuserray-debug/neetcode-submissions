class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in range(len(tokens)):
            if tokens[i] not in {"+", "-", "*", "/"}:
                digit = int(tokens[i])
                stack.append(digit)
            else:
                t1 = stack.pop()
                t2 = stack.pop()
                opt = tokens[i]
                match opt:
                    case '+':
                        stack.append((t1 + t2))
                    case '-':
                        stack.append((t2 - t1))
                    case '*':
                        stack.append((t1 * t2))
                    case '/':
                        stack.append(int(t2 / t1))
        return stack[-1]