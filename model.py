import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# Feature engineering çıktısını yükle
feature_df = pd.read_csv("feature_data.csv")

# X ve y ayır
X = feature_df.drop("Winner", axis=1)
y = feature_df["Winner"]

# Train / Test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Decision Tree modeli
model = DecisionTreeClassifier(
    max_depth=5,
    random_state=42
)

# Modeli eğit
model.fit(X_train, y_train)

# Tahmin
y_pred = model.predict(X_test)

# Sonuçlar
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))
