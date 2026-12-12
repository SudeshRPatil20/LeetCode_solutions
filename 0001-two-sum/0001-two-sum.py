class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        a={}

        for i,e in enumerate(nums):
            val = target - e
            if val in a:
                return (a[val] , i)
            a[e] = i
        return