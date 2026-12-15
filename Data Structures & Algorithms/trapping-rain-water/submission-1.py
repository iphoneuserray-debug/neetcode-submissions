class Solution:
    def trap(self, height: List[int]) -> int:
        i, j = 0, len(height) - 1
        pre_h = 0
        l_h, r_h = 0, 0
        area = 0

        while i < j - 1:
            
            l_h, r_h = height[i], height[j]
            
            if l_h > pre_h and r_h > pre_h:
                
                area += (min(l_h, r_h) - pre_h) * (j - i - 1)
                pre_h = min(l_h, r_h)
            if l_h > r_h:
                area -= min(pre_h, height[j - 1])
                j -= 1
            else:
                area -= min(pre_h, height[i + 1])
                i += 1
        return area

