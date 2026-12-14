1
2class Solution:
3    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
4        maximum = max(candies)
5
6        result = []
7
8        for candy in candies:
9            if candy + extraCandies >= maximum:
10                result.append(True)
11            else:
12                result.append(False)
13
14        return result
15