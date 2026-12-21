class Solution:
    def isPalindrome(self, s: str) -> bool:
        l=[]
        l2=[]
        for i in s:
            if i.isalnum():
                l.append(i.lower())
        for i in range(len(s)-1,-1,-1):
            if s[i].isalnum():
                l2.append(s[i].lower())
        return l==l2

