class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        dict_strs = {}

        for x in strs:
            tup = [0]*26
            for y in x:
                tup[ord(y)-97] += 1

            key = tuple(tup)
            if key in dict_strs:
                dict_strs[key].append(x)
            else:
                dict_strs[key] = [x]

        return list(dict_strs.values())