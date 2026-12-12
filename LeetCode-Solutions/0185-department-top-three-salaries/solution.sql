1SELECT
2    d.name AS Department,
3    e.name AS Employee,
4    e.salary AS Salary
5FROM (
6    SELECT
7        name,
8        salary,
9        departmentId,
10        DENSE_RANK() OVER (
11            PARTITION BY departmentId
12            ORDER BY salary DESC
13        ) AS rnk
14    FROM Employee
15) e
16JOIN Department d
17    ON e.departmentId = d.id
18WHERE e.rnk <= 3;