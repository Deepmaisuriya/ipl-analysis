import pandas as pd

# Load the raw data
df = pd.read_csv("data/deliveries.csv")

# Old team name -> current team name
team_names = {
    "Delhi Daredevils": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
    "Rising Pune Supergiants": "Rising Pune Supergiant",
}

# Fix the names in both team columns
df["batting_team"] = df["batting_team"].replace(team_names)
df["bowling_team"] = df["bowling_team"].replace(team_names)

# Save a clean copy (the raw file stays unchanged)
df.to_csv("data/deliveries_clean.csv", index=False)

print("Teams after cleaning:", df["batting_team"].nunique())