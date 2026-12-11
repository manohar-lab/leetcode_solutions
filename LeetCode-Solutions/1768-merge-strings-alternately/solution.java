1class Solution {
2    public String mergeAlternately(String word1, String word2) {
3        StringBuilder result = new StringBuilder();
4
5        int i = 0;
6
7        while (i < word1.length() || i < word2.length()) {
8
9            if (i < word1.length()) {
10                result.append(word1.charAt(i));
11            }
12
13            if (i < word2.length()) {
14                result.append(word2.charAt(i));
15            }
16
17            i++;
18        }
19
20        return result.toString();
21    }
22}