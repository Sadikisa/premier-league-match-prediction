import pandas as pd

df = pd.read_csv("premier_league_cleaned.csv")

# Beraberlikleri çıkar
df = df[df["Outcome"] != "Draw"].reset_index(drop=True)

# Takım istatistiklerini tutacak yapı
team_stats = {}

def init_team(team):
    if team not in team_stats:
        team_stats[team] = {
            "matches": 0,
            "wins": 0,
            "goals_scored": 0,
            "goals_conceded": 0
        }

features = []

for _, row in df.iterrows():
    home = row["home"]
    away = row["away"]
    hg = row["HomeGoals"]
    ag = row["AwayGoals"]

    init_team(home)
    init_team(away)

    # Maçtan ÖNCEKİ istatistikler
    home_matches = team_stats[home]["matches"]
    away_matches = team_stats[away]["matches"]

    home_win_rate = team_stats[home]["wins"] / home_matches if home_matches > 0 else 0
    away_win_rate = team_stats[away]["wins"] / away_matches if away_matches > 0 else 0

    home_avg_goals = team_stats[home]["goals_scored"] / home_matches if home_matches > 0 else 0
    away_avg_goals = team_stats[away]["goals_scored"] / away_matches if away_matches > 0 else 0

    home_avg_conceded = team_stats[home]["goals_conceded"] / home_matches if home_matches > 0 else 0
    away_avg_conceded = team_stats[away]["goals_conceded"] / away_matches if away_matches > 0 else 0

    # Kazanan
    winner = "Home" if hg > ag else "Away"

    features.append([
        home_win_rate, away_win_rate,
        home_avg_goals, away_avg_goals,
        home_avg_conceded, away_avg_conceded,
        winner
    ])

    # Maç SONRASI istatistikleri güncelle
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

# Yeni veri seti
feature_df = pd.DataFrame(features, columns=[
    "home_win_rate", "away_win_rate",
    "home_avg_goals", "away_avg_goals",
    "home_avg_conceded", "away_avg_conceded",
    "Winner"
])

print(feature_df.head())
print(feature_df.info())
feature_df.to_csv("feature_data.csv", index=False)
print("Feature data saved as feature_data.csv")

