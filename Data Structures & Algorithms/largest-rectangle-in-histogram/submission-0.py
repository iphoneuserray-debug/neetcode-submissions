class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        mx = 0

        for i, l in enumerate(heights):
            if stack and l < stack[-1][1]:
                j = len(stack) - 1
                boundary = j
                while j >= 0 and stack[j][1] > l:
                    area = (i - stack[j][0]) * stack[j][1]
                    mx = area if area > mx else mx
                    boundary = stack.pop()[0]
                    j -= 1
                stack.append([boundary, l])    
            else:    
                stack.append([i, l])
        j = len(stack) - 1
        while stack and j >= 0:
            area = (len(heights) - stack[j][0]) * stack[j][1]
            mx = area if area > mx else mx
            stack.pop()
            j-=1
        
        return mx