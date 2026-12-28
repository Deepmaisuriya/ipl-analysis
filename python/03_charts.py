import os
import pandas as pd
import matplotlib.pyplot as plt

# Load the clean data and drop super overs
df = pd.read_csv("data/deliveries_clean.csv")
df = df[df["inning"] <= 2]

# Make sure the charts folder exists
os.makedirs("charts", exist_ok=True)


def bar_chart(data, title, xlabel, filename):
    """Draw, save and show a horizontal bar chart."""
    plt.figure(figsize=(10, 6))
    plt.barh(data.index, data.values)
    plt.gca().invert_yaxis()  # highest value on top
    plt.title(title)
    plt.xlabel(xlabel)
    plt.tight_layout()
    plt.savefig(f"charts/{filename}")
    plt.show()


# Chart 1: top run scorers
top_batters = df.groupby("batter")["batsman_runs"].sum().nlargest(10)
bar_chart(top_batters, "Top 10 IPL Run Scorers", "Runs", "top_batters.png")

# Chart 2: top wicket takers (only dismissals credited to the bowler)
bowler_kinds = ["caught", "bowled", "lbw", "stumped",
                "caught and bowled", "hit wicket"]
wickets = df[df["dismissal_kind"].isin(bowler_kinds)]
top_bowlers = wickets.groupby("bowler").size().nlargest(10)
bar_chart(top_bowlers, "Top 10 IPL Wicket Takers", "Wickets", "top_bowlers.png")


# Chart 3: top six hitters
sixes = df[df["batsman_runs"] == 6]
top_sixes = sixes.groupby("batter").size().nlargest(10)
bar_chart(top_sixes, "Top 10 IPL Six Hitters", "Sixes", "top_sixes.png")


# Chart 4: total runs by team
team_runs = df.groupby("batting_team")["total_runs"].sum().nlargest(10)
bar_chart(team_runs, "Top 10 IPL Teams by Total Runs", "Runs", "team_runs.png")


# Chart 5: average runs per match for each team
match_runs = df.groupby(["batting_team", "match_id"])["total_runs"].sum()
avg_runs = match_runs.groupby("batting_team").mean().nlargest(10)
bar_chart(avg_runs, "Top 10 IPL Teams by Average Runs per Match",
          "Average runs", "team_avg_runs.png")