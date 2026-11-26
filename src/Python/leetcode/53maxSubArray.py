class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        dp = nums[0]
        maxSum = nums[0]
        for i in range(1, len(nums)):
            dp = max(nums[i], dp + nums[i])
            maxSum = max(dp, maxSum)
        return maxSum
