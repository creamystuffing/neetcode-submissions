class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums_sorted = sorted(nums)
        result = []

        for i in range(len(nums)-2):
            if i > 0 and nums_sorted[i] == nums_sorted[i-1]:
                continue

            target = - nums_sorted[i]
            index = [i+1, len(nums)-1]

            while index[0] < index[1]:
                value1 = nums_sorted[index[0]]
                value2 = nums_sorted[index[1]]
                if value1 + value2 > target:
                    index[1] -= 1
                elif value1 + value2 < target:
                    index[0] += 1
                else:
                    result.append([-target, value1, value2])
                    index[0] += 1
                    index[1] -= 1

                    while index[0] < index[1] and nums_sorted[index[0]] == value1:
                        index[0] += 1

                    while index[0] < index[1] and nums_sorted[index[1]] == value2:
                        index[1] -= 1
         
        return result