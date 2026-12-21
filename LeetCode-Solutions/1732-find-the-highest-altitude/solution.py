1
2class Solution:
3    def largestAltitude(self, gain: List[int]) -> int:
4        altitude = 0
5        highest = 0
6
7        for i in gain:
8            altitude += i
9            highest = max(highest, altitude)
10
11        return highest
12