class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        running_product_l = 1
        running_product_r = 1
        right = [1] *len(nums)
        left = [1] *len(nums)

        for i in range(len(nums)):
            left[i] = running_product_l
            running_product_l *= nums[i]

            right[-1-i] = running_product_r
            running_product_r *= nums[-1-i]

        result = [1] * len(nums)
        for i in range(len(nums)):
            result[i] = left[i] * right[i]
        
        return result
        