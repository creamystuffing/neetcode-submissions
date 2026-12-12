class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        dict_nums = {}
        dict_nums[nums[0]] = 0

        for num in range(1, len(nums)):
            x = target - nums[num]
            if x in dict_nums:
                return [dict_nums[x], num]
            else:
                dict_nums[nums[num]] = num

        return
