class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        L = [1] * n
        R = [1] * n
        answer = [1] * n

        L[0] = nums[0]
        R[n - 1] = nums[n - 1]
        for i in range(1, n):
            L[i] = nums[i] * L[i - 1]
        for j in range(n - 2, -1, -1):
            R[j] = nums[j] * R[j + 1]
        for k in range(n):
            left = L[k - 1] if k - 1 >= 0 else 1
            right = R[k + 1] if k + 1 < n else 1
            answer[k] = left * right
        return answer


Solution().productExceptSelf([1, 2, 3, 4])
