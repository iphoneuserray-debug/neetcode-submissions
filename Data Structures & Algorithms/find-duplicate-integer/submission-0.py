class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        s = 0
        m = 0

        for n in nums:
            if n >= m:
                m = n
            s += n
        f = (1 + m ) * m / 2
        res = (int) (s - f) // (len(nums) - m)
        return res