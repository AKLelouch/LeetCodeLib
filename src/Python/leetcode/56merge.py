class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])

        res = []
        current = [intervals[0][0], intervals[0][1]]
        for i in range(1, len(intervals)):
            if current[1] < intervals[i][0]:
                res.append(current)
                current = [intervals[i][0], intervals[i][1]]
            if current[1] < intervals[i][1]:
                current[1] = intervals[i][1]
        res.append(current)
        return res


print(Solution().merge([[1, 3], [8, 10], [2, 6], [15, 18]]))
