class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        left = 0
        right = 1
        charSet = set()
        charSet.add(s[left])
        currentLen = 1
        maxLen = 1
        while right < len(s):
            if s[right] not in charSet:
                charSet.add(s[right])
                currentLen += 1
                maxLen = max(maxLen, currentLen)
                right += 1
            elif s[right] in charSet:
                charSet.remove(s[left])
                left += 1
                currentLen -= 1

        return maxLen


print(Solution().lengthOfLongestSubstring("abcabcbb"))
