WITH grouped AS (
  SELECT merchant, day, token, count(*) AS n,
         sum(CASE WHEN cents > 0 AND cents < :cap THEN 1 ELSE 0 END) AS small
  FROM tx GROUP BY merchant, day, token
)
SELECT merchant, sum(CASE WHEN small >= 2 THEN small ELSE 0 END) AS repeats,
       sum(CASE WHEN small >= 2 THEN 1 ELSE 0 END) AS clusters, sum(small), sum(n)
FROM grouped GROUP BY merchant ORDER BY repeats DESC, merchant
