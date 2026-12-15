1
2class Solution:
3    def canPlaceFlowers(self, flowerbed, n):
4        for i in range(len(flowerbed)):
5            if flowerbed[i] == 0:
6                if (i == 0 or flowerbed[i-1] == 0) and \
7                   (i == len(flowerbed)-1 or flowerbed[i+1] == 0):
8
9                    flowerbed[i] = 1
10                    n -= 1
11
12            if n <= 0:
13                return True
14
15        return False
16