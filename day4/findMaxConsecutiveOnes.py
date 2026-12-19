class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        c=0
        l=0
        for i in nums:
            if i==1:
                c+=1
                if l>c:
                    l=c
            else:
                c=0
        return l
