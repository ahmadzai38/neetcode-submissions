class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)

        preFix = 1
        for i in range(len(nums)):
            res[i] = preFix
            preFix *= nums[i]
        postFix = 1
        for j in range(len(nums)-1,-1,-1):
           res[j] *= postFix
           postFix *= nums[j]
        return res