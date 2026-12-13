1
2class Solution {
3    public String gcdOfStrings(String str1, String str2) {
4
5        if (!(str1 + str2).equals(str2 + str1)) {
6            return "";
7        }
8
9        int gcd = findGCD(str1.length(), str2.length());
10
11        return str1.substring(0, gcd);
12    }
13
14    public int findGCD(int a, int b) {
15        if (b == 0) {
16            return a;
17        }
18
19        return findGCD(b, a % b);
20    }
21}
22