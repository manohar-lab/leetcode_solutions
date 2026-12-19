1
2class Solution:
3    def findMaxAverage(self, nums: List[int], k: int) -> float:
4        window_sum = sum(nums[:k])
5        max_sum = window_sum
6
7        for i in range(k, len(nums)):
8            window_sum += nums[i] - nums[i - k]
9            max_sum = max(max_sum, window_sum)
10
11        return max_sum / k
12