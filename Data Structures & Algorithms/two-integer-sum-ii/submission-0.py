class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        index = [1, len(numbers)]
        value1 = numbers[0]
        value2 = numbers[len(numbers)-1]

        for i in range(len(numbers)):
            if value1 + value2 > target:
                index[1] -= 1
                value2 = numbers[index[1]-1]
            elif value1 + value2 < target:
                index[0] += 1
                value1 = numbers[index[0]-1]
            else:
                return index
