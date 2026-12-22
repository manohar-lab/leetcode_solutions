1
2class Solution:
3    def pivotIndex(self, nums: List[int]) -> int:
4        total = sum(nums)
5        left_sum = 0
6
7        for i in range(len(nums)):
8            right_sum = total - left_sum - nums[i]
9
10            if left_sum == right_sum:
11                return i
12
13            left_sum += nums[i]
14
15        return -1
16