1
2class Solution:
3    def replaceDigits(self, s: str) -> str:
4        s = list(s)
5
6        for i in range(1, len(s), 2):
7            s[i] = chr(ord(s[i - 1]) + int(s[i]))
8
9        return "".join(s)
10