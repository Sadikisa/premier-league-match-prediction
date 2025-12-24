import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load original match data
df = pd.read_csv("premier_league_cleaned.csv")

# Remove draws
df = df[df["Outcome"] != "Draw"]

# Build team statistics
team_stats = {}

def init_team(team):
    if team not in team_stats:
        team_stats[team] = {
            "matches": 0,
            "wins": 0,
            "goals_scored": 0,
            "goals_conceded": 0
        }

for _, row in df.iterrows():
    home = row["home"]
    away = row["away"]
    hg = row["HomeGoals"]
    ag = row["AwayGoals"]

    init_team(home)
    init_team(away)

    team_stats[home]["matches"] += 1
    team_stats[away]["matches"] += 1

    team_stats[home]["goals_scored"] += hg
    team_stats[home]["goals_conceded"] += ag

    team_stats[away]["goals_scored"] += ag
    team_stats[away]["goals_conceded"] += hg

    if hg > ag:
        team_stats[home]["wins"] += 1
    else:
        team_stats[away]["wins"] += 1

# Convert to DataFrame
team_df = pd.DataFrame.from_dict(team_stats, orient="index")

team_df["win_rate"] = team_df["wins"] / team_df["matches"]
team_df["avg_goals"] = team_df["goals_scored"] / team_df["matches"]
team_df["avg_conceded"] = team_df["goals_conceded"] / team_df["matches"]

# Load feature data and train model
feature_df = pd.read_csv("feature_data.csv")

X = feature_df.drop("Winner", axis=1)
y = feature_df["Winner"]

model = DecisionTreeClassifier(max_depth=5, random_state=42)
model.fit(X, y)

# ===== USER INPUT =====
home_team = input("Home team: ").strip()
away_team = input("Away team: ").strip()

if home_team not in team_df.index or away_team not in team_df.index:
    print("One of the teams does not exist in the dataset.")
    exit()

# Build input features CORRECTLY
input_df = pd.DataFrame([{
    "home_win_rate": team_df.loc[home_team, "win_rate"],
    "away_win_rate": team_df.loc[away_team, "win_rate"],
    "home_avg_goals": team_df.loc[home_team, "avg_goals"],
    "away_avg_goals": team_df.loc[away_team, "avg_goals"],
    "home_avg_conceded": team_df.loc[home_team, "avg_conceded"],
    "away_avg_conceded": team_df.loc[away_team, "avg_conceded"]
}])

prediction = model.predict(input_df)[0]

print("\nPrediction Result:")
print(f"{home_team} vs {away_team} → Likely Winner: {prediction}")
