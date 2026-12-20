class Solution:
    def getSecondLargest(self, arr: list[int]) -> int:
        f_large=arr[0]
        s_large=-1
        for i in arr:
            if i>f:
                s=f
                f=i
            elif s<i<f:
                s=i
        return s
