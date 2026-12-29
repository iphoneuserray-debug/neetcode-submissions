class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            if len(stack) == 0 or t <= stack[-1][1]:
                stack.append([i, t])
            else:
                j = len(stack) - 1
                while j >= 0 and stack[j][1] < t:
                    s = stack.pop()
                    res[s[0]] = i - s[0]
                    j -= 1
                stack.append([i, t])
        return res

