class Solution:
    def checkValidString(self, s: str) -> bool:
        stack = []
        star = []
        i = 0
        for c in s:
            if c == '(':
                stack.append(i)
            elif c == '*':
                star.append(i)
            else:
                if len(stack) > 0:
                    stack.pop()
                elif len(star) > 0:
                    star.pop()
                else:
                    return False
            i += 1
        i = 0
        while len(star) > 0  and len(stack) > 0:
            if stack[-1] > star[-1]:
                return False
            stack.pop()
            star.pop()
        if len(stack) > 0:
            return False
        return True