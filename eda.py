import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("premier_league_cleaned.csv")

print(df.head())
print(df.info())
outcome_counts = df["Outcome"].value_counts()
print(outcome_counts)
#Maç sonucu dağılımı (Outcome)
outcome_counts.plot(kind="bar")
plt.title("Match Outcome Distribution")
plt.xlabel("Outcome")
plt.ylabel("Number of Matches")
plt.show()

avg_goals = df[["HomeGoals", "AwayGoals"]].mean()
print(avg_goals)
#Ev sahibi vs deplasman gol karşılaştırması
avg_goals.plot(kind="bar")
plt.title("Average Goals: Home vs Away")
plt.ylabel("Average Goals")
plt.show()
#En sık görülen skorlar
score_counts = (df["HomeGoals"].astype(str) + "-" + df["AwayGoals"].astype(str)).value_counts().head(10)
print(score_counts)

score_counts.plot(kind="bar")
plt.title("Most Common Match Scores")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.show()

#Toplam gol dağılımı
df["TotalGoals"] = df["HomeGoals"] + df["AwayGoals"]

plt.hist(df["TotalGoals"], bins=7)
plt.title("Distribution of Total Goals per Match")
plt.xlabel("Total Goals")
plt.ylabel("Number of Matches")
plt.show()
