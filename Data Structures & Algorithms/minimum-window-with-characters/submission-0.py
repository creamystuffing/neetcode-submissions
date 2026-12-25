class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        
        hash_t = {}
        for i in t:
            if i not in hash_t:
                hash_t[i] = 1
            else:
                hash_t[i] += 1
        
        x = 0
        hash_s = {}
        have = 0
        need = len(hash_t)
        result = []
        min_length = float("inf")

        for y in range(len(s)):
            if s[y] not in hash_s:
                hash_s[s[y]] = 1
            else:
                hash_s[s[y]] += 1

            if s[y] in hash_t and hash_s[s[y]] == hash_t[s[y]]:
                have += 1

            while have == need:
                
                if y - x + 1 < min_length:
                    min_length = y - x + 1
                    result = [x, y]

                hash_s[s[x]] -= 1

                if s[x] in hash_t and hash_s[s[x]] < hash_t[s[x]]:
                    have -= 1
                
                x += 1

        if min_length == float("inf"):
            return ""

        return s[result[0]:result[1] + 1]
