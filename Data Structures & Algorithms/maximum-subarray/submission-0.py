class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        dp = [0] * (len(nums) +1)

        for i in range(len(nums)):
            if (nums[i] + dp[i]) > nums[i]:
                dp[i + 1] = nums[i] + dp[i]
            else:
                dp[i + 1] = nums[i]
        
        return max(dp[1:])
            