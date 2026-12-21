class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        running_product_l = 1
        result = [1] * len(nums)

        for i in range(len(nums)):
            result[i] = running_product_l
            running_product_l *= nums[i]

        running_product_r = 1
        for i in range(len(nums)-1, -1, -1):
            result[i] *= running_product_r
            running_product_r *= nums[i]
        
        return result
        