class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for i in strs:
            encoded_str += str(len(i)) + "#" + i
        return encoded_str

    def decode(self, s: str) -> List[str]:
        seperator_int = ""
        decoded_strs = []
        while s:
            if s[0] == "#":
                s = s[1:]
                seperator_int = int(seperator_int)
                decoded_strs.append(s[:seperator_int])
                s = s[seperator_int:]
                seperator_int = str(seperator_int)
                seperator_int = ""
            else:
                seperator_int += s[0]
                s = s[1:]
        
        return decoded_strs