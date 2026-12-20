class Solution:
    def countFreq(self, arr: list[int]) -> list[list[int]]:
        d={}
        for i in arr:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        l=[]
        for i in d:
            l+=[[i,d[i]]]
            
        return l
