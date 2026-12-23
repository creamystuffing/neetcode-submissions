class Solution:
    def maxArea(self, heights: List[int]) -> int:
        result = 0
        index = [0,len(heights)-1]

        while index[0] < index[1]:
            water = (index[1] - index[0]) * min(heights[index[0]],heights[index[1]])
            result = max(water,result)

            if heights[index[0]] < heights[index[1]]:
                index[0] += 1

                while (heights[index[0]] <= heights[index[0]-1]) and (index[0] < index[1]):
                    index[0] += 1
            
            else:
                index[1] -= 1

                while (heights[index[1]] <= heights[index[1]+1]) and (index[0] < index[1]):
                    index[1] -= 1
        
        return result

            