class Solution:
    def longestPalindrome(self, s: str) -> int:
        length=0
        d={}
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in d:
            if d[i]%2==0:
                length+=d[i]
            else:
                length+=d[i]-1
        if length<len(s):
            length+=1
        return length
