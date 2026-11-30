class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        res = []
        for i in nums:
            res.append(product)
            product = i * product

        product=1
        for i in range(len(nums)-1, -1,-1):
            res[i] = res[i] * product 
            product *= nums[i]

        return res