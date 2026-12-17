1
2class Solution:
3    def moveZeroes(self, nums: List[int]) -> None:
4        j = 0
5
6        for i in range(len(nums)):
7            if nums[i] != 0:
8                nums[j], nums[i] = nums[i], nums[j]
9                j += 1
10