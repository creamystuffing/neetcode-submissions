class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        dict_freq = {}
        o = [[] for x in range(len(nums) + 1)]

        for num in nums:
            if num in dict_freq:
                dict_freq[num] += 1
            else:
                dict_freq[num] = 1
            
        for num, freq in dict_freq.items():
            o[freq].append(num)

        result = []
        for x in range(len(o) -1,0,-1):
            for num in o[x]:
                result.append(num)

                if len(result) == k:
                    return result
