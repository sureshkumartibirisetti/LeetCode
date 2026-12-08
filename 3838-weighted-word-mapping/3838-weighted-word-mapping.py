class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        str=""
        for i in words:
            res=0
            for j in i:
                res+=weights[ord(j)-97]
            str+=chr(122-(res%26))
        return str 
        