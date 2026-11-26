class Solution:
    def longestConsecutive1(self, nums: list[int]) -> int:  # 超时
        numsSet = set()
        numsMap = {}
        res = 0
        for n in nums:
            numsMap[n] = 0
        for n in numsMap:
            if n in numsSet:
                continue
            currentMax = 1
            startNum = n
            currentNum = n
            numsSet.add(startNum)
            while currentNum + 1 in nums:
                currentNum += 1
                if currentNum in numsSet:
                    currentMax += numsMap[currentNum]
                    break
                else:
                    currentMax += 1
                numsSet.add(currentNum)

            res = max(res, currentMax)
            while currentMax > 0 and numsMap[startNum] == 0:
                numsMap[startNum] = currentMax
                startNum += 1
                currentMax -= 1
        return res

    def longestConsecutive(self, nums: list[int]) -> int:  # 超时
        numsSet = set(nums)
        res = 0
        for n in numsSet:
            if n - 1 in numsSet:
                # 不是起点
                continue
            m = n
            while m + 1 in numsSet:
                m = m + 1
            res = max(res, m - n + 1)
        return res


print(Solution().longestConsecutive([100, 4, 200, 1, 3, 2]))
