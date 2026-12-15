class Solution:
    def minMoves(self, nums: List[int]) -> int:
        m=0
        res=0
        for i in nums:
            if (i>m):
                m=i
        for i in nums:
            res+=m-i
        return res
        