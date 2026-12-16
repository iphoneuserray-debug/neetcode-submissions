class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        if len(nums) <2:
            return max(nums)
        while l < r:
            mid = (l + r) // 2

            if nums[r] < nums[mid]:
                l = mid + 1
            else:
                r = mid
        return min(nums[l], nums[r], nums[mid])
        