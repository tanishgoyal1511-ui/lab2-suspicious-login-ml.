"""Lab 2: Detecting Suspicious Login Activity Using Machine Learning (ENSP355)."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Q1: load and clean
df = pd.read_csv("Lab 2.csv")
print("Missing values before cleaning:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())
df = df.drop(columns=["cluster"], errors="ignore").drop_duplicates().copy()
for col in ["failed_logins", "download_mb"]:
    df[col] = df[col].fillna(df[col].median())
print("Final rows:", len(df))

# Q2: split
features = ["failed_logins", "login_hour", "new_device", "download_mb"]
X, y = df[features], df["label"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
print("Training rows:", len(X_train), "Testing rows:", len(X_test))

# Q3: decision tree
model = DecisionTreeClassifier(max_depth=4, random_state=42).fit(X_train, y_train)
y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")
print(confusion_matrix(y_test, y_pred, labels=["Normal", "Suspicious"]))
ConfusionMatrixDisplay.from_predictions(y_test, y_pred, labels=["Normal", "Suspicious"])
plt.title("Decision Tree Confusion Matrix")
plt.savefig("confusion_matrix.png", dpi=120)
plt.close()

# Q4: k-means
X_scaled = StandardScaler().fit_transform(X)
df["cluster"] = KMeans(n_clusters=2, random_state=42, n_init=10).fit_predict(X_scaled)
print(df.groupby("cluster")[features].mean().round(2))
print(pd.crosstab(df["cluster"], df["label"]))

# Q5: feature importance and new records
importance = pd.DataFrame({"feature": features,
                           "importance": model.feature_importances_}
                          ).sort_values("importance", ascending=False)
print(importance)
plt.bar(importance["feature"], importance["importance"])
plt.title("Decision Tree Feature Importance")
plt.ylabel("Importance")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig("feature_importance.png", dpi=120)
plt.close()

new_records = pd.DataFrame([
    {"failed_logins": 0, "login_hour": 10, "new_device": 0, "download_mb": 45},
    {"failed_logins": 8, "login_hour": 2, "new_device": 1, "download_mb": 180},
    {"failed_logins": 2, "login_hour": 23, "new_device": 1, "download_mb": 900},
])
new_records["prediction"] = model.predict(new_records)
print(new_records)

# Q6: save result
df.to_csv("Lab2_Login_ML_Result.csv", index=False)
print("Saved: Lab2_Login_ML_Result.csv")
