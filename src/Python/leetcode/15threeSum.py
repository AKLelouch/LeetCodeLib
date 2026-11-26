class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []
        a = -1
        while a < len(nums) - 2:
            a += 1
            b = a + 1
            c = len(nums) - 1
            if a > 0 and nums[a] == nums[a - 1]:
                continue

            while b < c:
                total = nums[a] + nums[b] + nums[c]
                if total < 0:
                    b += 1
                elif total > 0:
                    c -= 1
                elif total == 0:
                    li = [nums[a], nums[b], nums[c]]
                    result.append(li)
                    b += 1
                    c -= 1
                    while b < c and nums[b] == nums[b - 1]:
                        b += 1

                    while b < c and nums[c] == nums[c + 1]:
                        c -= 1
        return result


print(Solution().threeSum([-1, 0, 1, 2, -1, -4]))
