class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        res=nums+([0]*len(nums))
        l=len(nums)
        for i in range(0,l):
            res[l+i]=nums[l-i-1]
        return res
        