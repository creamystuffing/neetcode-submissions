class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        hash_s1 = {}
        for i in s1:
            if i in hash_s1:
                hash_s1[i] += 1
            else:
                hash_s1[i] = 1

        hash_s2 = {}

        for i in range(len(s1)):
            if s2[i] in hash_s2:
                hash_s2[s2[i]] += 1
            else:
                hash_s2[s2[i]] = 1
        
        if hash_s1 == hash_s2:
            return True
        
        x = 0
        y = len(s1) - 1

        for i in range(1,len(s2) - len(s1)+1):
            hash_s2[s2[x]] -= 1
            if hash_s2[s2[x]] == 0:
                del hash_s2[s2[x]]

            x += 1
            y += 1
            
            if s2[y] in hash_s2:
                hash_s2[s2[y]] += 1
            else:
                hash_s2[s2[y]] = 1

            if hash_s2 == hash_s1:
                return True
        return False