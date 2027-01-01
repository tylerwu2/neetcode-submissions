class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}
        longest = 0
        l = 0
        for r in range(len(s)):
            if s[r] in last:
                l = max(last[s[r]] + 1, l)
            last[s[r]] = r
            longest = max(longest, r - l + 1)
        return longest
                