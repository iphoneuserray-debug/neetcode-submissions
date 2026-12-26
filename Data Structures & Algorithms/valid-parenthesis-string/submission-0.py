class Solution:
    def checkValidString(self, s: str) -> bool:
        stack = []
        star_count = 0

        for c in s:
            if c == '(':
                stack.append(0)
            elif c == '*':
                star_count += 1
            else:
                if len(stack) >0:
                    stack.pop()
                elif star_count > 0:
                    star_count -= 1
                else:
                    return False
        
        while star_count > 0  and len(stack) > 0:
            stack.pop()
            star_count -= 1
        if len(stack) >0:
            return False
        return True