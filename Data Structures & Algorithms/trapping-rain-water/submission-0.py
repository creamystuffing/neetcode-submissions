class Solution:
    def trap(self, height: List[int]) -> int:
        left = [0] * len(height)
        wall_l = 0
        for i in range(len(height)):
            left[i] = wall_l
            wall_l = max(wall_l, height[i])
        right = [0] * len(height)
        wall_r = 0
        for i in range(len(height)-1,-1,-1):
            right[i] = wall_r
            wall_r = max(wall_r, height[i])
        
        rain = 0
        for i in range(len(height)):
            rain += max(0, min(left[i], right[i]) - height[i])

        return rain