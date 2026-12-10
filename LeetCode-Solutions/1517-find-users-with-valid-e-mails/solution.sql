1
2SELECT *
3FROM Users
4WHERE REGEXP_LIKE(
5    mail,
6    '^[A-Za-z][A-Za-z0-9_.-]*@leetcode\\.com$',
7    'c'
8);
9