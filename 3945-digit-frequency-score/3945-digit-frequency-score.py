class Solution:
    def digitFrequencyScore(self, num: int) -> int:
        res=0
        while (num>0):
            temp=num%10
            res+=temp
            num=num//10
        return res
        