# IPL Data Analysis

Ball-by-ball analysis of 1,095 IPL matches using SQL, Python and Matplotlib.

## Tools
PostgreSQL, Python, Pandas, Matplotlib

## Data
Ball-by-ball data from the Kaggle dataset
[IPL Complete Dataset (2008-2024)](https://www.kaggle.com/datasets/patrickb1912/ipl-complete-dataset-20082020).
Original source: Cricsheet. Download `deliveries.csv` and put it in the `data` folder.

## How to run
1. Put deliveries.csv in the data folder.
2. Install: pip install pandas matplotlib sqlalchemy psycopg2-binary
3. Create a PostgreSQL database named ipl and set your password in load_postgres.py.
4. Run load_postgres.py, then the queries in sql/01_basics.sql.
5. Run python/02_clean.py, then python/03_charts.py.

## Key findings
- V Kohli is the top run scorer (8,004 runs).
- YS Chahal has the most wickets (205).
- CH Gayle has hit the most sixes (357).
- Mumbai Indians have the most total runs, but Gujarat Titans have the highest average per match.

![Average runs per match](charts/team_avg_runs.png)
![Top run scorers](charts/top_batters.png)
![Top wicket takers](charts/top_bowlers.png)
![Top six hitters](charts/top_sixes.png)