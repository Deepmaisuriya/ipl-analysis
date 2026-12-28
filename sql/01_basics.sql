-- Confirm that the data is loaded
SELECT COUNT(*) FROM deliveries;



-- Top 10 run scorers, excluding super overs
SELECT batter, SUM(batsman_runs) AS total_runs
FROM deliveries
WHERE inning <= 2
GROUP BY batter
ORDER BY total_runs DESC
LIMIT 10;


-- Top 10 wicket takers (only dismissals credited to the bowler)
SELECT bowler, COUNT(*) AS total_wickets
FROM deliveries
WHERE is_wicket = 1
  AND inning <= 2
  AND dismissal_kind IN ('caught', 'bowled', 'lbw', 'stumped', 'caught and bowled', 'hit wicket')
GROUP BY bowler
ORDER BY total_wickets DESC
LIMIT 10;



-- Top 10 four hitters
SELECT batter, COUNT(*) AS total_fours
FROM deliveries
WHERE batsman_runs = 4 AND inning <= 2
GROUP BY batter
ORDER BY total_fours DESC
LIMIT 10;

-- Top 10 six hitters
SELECT batter, COUNT(*) AS total_sixes
FROM deliveries
WHERE batsman_runs = 6 AND inning <= 2
GROUP BY batter
ORDER BY total_sixes DESC
LIMIT 10;



-- Best strike rates (minimum 1000 balls faced)
SELECT batter,
       SUM(batsman_runs) AS runs,
       COUNT(*) AS balls,
       ROUND(SUM(batsman_runs) * 100.0 / COUNT(*), 2) AS strike_rate
FROM deliveries
WHERE inning <= 2
  AND (extras_type IS NULL OR extras_type <> 'wides')
GROUP BY batter
HAVING COUNT(*) >= 1000
ORDER BY strike_rate DESC
LIMIT 10;


-- Best economy rates (minimum 1000 legal balls)
SELECT bowler,
       ROUND(
           SUM(CASE WHEN extras_type IN ('byes', 'legbyes', 'penalty') THEN batsman_runs
                    ELSE total_runs END) * 6.0
           / SUM(CASE WHEN extras_type IN ('wides', 'noballs') THEN 0 ELSE 1 END), 2) AS economy
FROM deliveries
WHERE inning <= 2
GROUP BY bowler
HAVING SUM(CASE WHEN extras_type IN ('wides', 'noballs') THEN 0 ELSE 1 END) >= 1000
ORDER BY economy
LIMIT 10;