import pandas as pd

# LOAD DATA
df = pd.read_csv("premier_league_data.csv")

# NORMALIZE COLUMN NAMES
df.columns = df.columns.str.strip().str.lower()

# DROP MISSING VALUES
df = df.dropna(subset=["home", "score", "away", "venue"])

# CLEAN SCORE COLUMN
df["score"] = df["score"].str.replace("–", "-", regex=False)

# SPLIT SCORE INTO GOALS
df[["HomeGoals", "AwayGoals"]] = df["score"].str.split("-", expand=True)

df["HomeGoals"] = df["HomeGoals"].astype(int)
df["AwayGoals"] = df["AwayGoals"].astype(int)

# CREATE MATCH OUTCOME
def match_outcome(row):
    if row["HomeGoals"] > row["AwayGoals"]:
        return "HomeWin"
    elif row["HomeGoals"] < row["AwayGoals"]:
        return "AwayWin"
    else:
        return "Draw"

df["Outcome"] = df.apply(match_outcome, axis=1)

# DROP RAW SCORE COLUMN
df = df.drop(columns=["score"])

# FINAL CHECK
print(df.head())
print(df.info())

# SAVE CLEANED DATA
df.to_csv("premier_league_cleaned.csv", index=False)

print("Preprocessing completed successfully.")
