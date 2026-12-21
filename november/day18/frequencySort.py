class Solution:
    def frequencySort(self, s: str) -> str:
        d={}
        res=""
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in range(len(d)):
            max_freq=max(d.values())
            for j in d:
                if d[j]==max_freq:
                    res+=j*max_freq
                    d[j]=0
                    
        return res
