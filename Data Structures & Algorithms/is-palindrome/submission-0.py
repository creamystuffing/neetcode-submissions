class Solution:
    def isPalindrome(self, s: str) -> bool:
        x = []
        for c in s:
            if c.isalnum():
                x.append(c.lower())
        
        for i in range(len(x) // 2):
            if x[i] != x[len(x)-1-i]:
                return False
        
        return True