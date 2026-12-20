class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            d[i]=1
        l=0
        for i in d:
            if (i-1) not in d:
                c=1
                current=i
                while current+1 in d:
                    c+=1
                    current+=1
                if c>l:
                    l=c
        return l
