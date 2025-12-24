import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# LOAD CLEANED DATA
# ==============================
df = pd.read_csv("premier_league_cleaned.csv")

# ==============================
# BASIC INFO
# ==============================
print(df.shape)
print(df.info())
print(df.head())

# ==============================
# OUTCOME DISTRIBUTION
# ==============================
outcome_counts = df["Outcome"].value_counts()
print(outcome_counts)

plt.figure()
outcome_counts.plot(kind="bar")
plt.title("Match Outcome Distribution")
plt.xlabel("Outcome")
plt.ylabel("Number of Matches")
plt.show()

# ==============================
# HOME VS AWAY GOALS (BOXPLOT)
# ==============================
plt.figure()
plt.boxplot([df["HomeGoals"], df["AwayGoals"]],
            labels=["Home Goals", "Away Goals"])
plt.title("Home vs Away Goals")
plt.ylabel("Goals")
plt.show()

# ==============================
# AVERAGE GOALS
# ==============================
print("Average Home Goals:", df["HomeGoals"].mean())
print("Average Away Goals:", df["AwayGoals"].mean())

# ==============================
# TOTAL GOALS PER MATCH
# ==============================
df["TotalGoals"] = df["HomeGoals"] + df["AwayGoals"]

plt.figure()
plt.hist(df["TotalGoals"], bins=10)
plt.title("Total Goals per Match Distribution")
plt.xlabel("Total Goals")
plt.ylabel("Number of Matches")
plt.show()

# ==============================
# MOST COMMON SCORELINES
# ==============================
df["Scoreline"] = df["HomeGoals"].astype(str) + "-" + df["AwayGoals"].astype(str)
print(df["Scoreline"].value_counts().head(5))

# ==============================
# TOP HOME WIN TEAMS
# ==============================
home_wins = df[df["Outcome"] == "HomeWin"]["home"].value_counts().head(5)
print(home_wins)

plt.figure()
home_wins.plot(kind="bar")
plt.title("Top 5 Teams with Most Home Wins")
plt.xlabel("Team")
plt.ylabel("Home Wins")
plt.show()

# ==============================
# TOP AWAY WIN TEAMS
# ==============================
away_wins = df[df["Outcome"] == "AwayWin"]["away"].value_counts().head(5)
print(away_wins)

plt.figure()
away_wins.plot(kind="bar")
plt.title("Top 5 Teams with Most Away Wins")
plt.xlabel("Team")
plt.ylabel("Away Wins")
plt.show()
