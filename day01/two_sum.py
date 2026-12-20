class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n=len(nums)
        for i in nums:
            for j in range(1,n+1):
                if i+nums[j]==target:
                    return [i,j]
