class Solution:
    def maxArea(self, height: list[int]) -> int:
        res = 0
        x = 0
        y = len(height) - 1
        while x < y:
            area = (y - x) * min(height[y], height[x])
            res = max(area, res)
            if height[x] < height[y]:
                x += 1
            else:
                y -= 1
        return res
