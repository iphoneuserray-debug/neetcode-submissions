class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []

        for i in range(len(position)):
            t = (target - position[i]) / speed[i]
            if not stack or t > stack[-1]:
                stack.append(t)
        
        return len(stack)
                