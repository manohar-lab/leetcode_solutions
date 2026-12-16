1
2class Solution:
3    def reverseVowels(self, s: str) -> str:
4        vowels = "aeiouAEIOU"
5        s = list(s)
6
7        left = 0
8        right = len(s) - 1
9
10        while left < right:
11            if s[left] not in vowels:
12                left += 1
13            elif s[right] not in vowels:
14                right -= 1
15            else:
16                s[left], s[right] = s[right], s[left]
17                left += 1
18                right -= 1
19
20        return "".join(s)
21
22