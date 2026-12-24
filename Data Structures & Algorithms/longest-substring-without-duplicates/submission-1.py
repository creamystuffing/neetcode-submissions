class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if s == "":
            return 0

        seen = {}
        length = 0
        x = 0
        
        for i in range(len(s)):
            if s[i] in seen:
                x = max(x, seen[s[i]] + 1)
            
            seen[s[i]] = i
            length = max(length, i - x + 1)

        return length