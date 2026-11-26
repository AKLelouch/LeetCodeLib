class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        preSum = 0
        preMap = {0: 1}
        res = 0

        for i in range(len(nums)):
            preSum += nums[i]
            if preSum - k in preMap:
                res += preMap[preSum - k]
            if preSum in preMap:
                preMap[preSum] += 1
            else:
                preMap[preSum] = 1

        return res


print(Solution().subarraySum([0, 0], 0))
