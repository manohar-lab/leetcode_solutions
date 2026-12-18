1
2class Solution:
3    def isSubsequence(self, s: str, t: str) -> bool:
4        i = 0
5
6        for j in range(len(t)):
7            if i < len(s) and s[i] == t[j]:
8                i += 1
9
10        return i == len(s)
11