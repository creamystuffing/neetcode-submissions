class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        result = 0

        for i in range(len(s)):
            if s[i] not in count:
                count[s[i]] = 1
            else:
                count[s[i]] += 1
            
            if (sum(count.values()) - max(count.values())) > k:
                count[s[left]] -= 1
                left += 1
            
            result = max(result, sum(count.values()))

        return result