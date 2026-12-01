import pandas as pd

df = pd.read_csv("data/SMSSpamCollection", sep="\t",
                 names=["label", "message"], quoting=3)

print(df.shape)
print(df["label"].value_counts())
print(df.head())
from sklearn.model_selection import train_test_split

# remove repeated messages
df = df.drop_duplicates()
print("After removing duplicates:", df.shape)

# convert labels to numbers
df["target"] = df["label"].map({"ham": 0, "spam": 1})

# 80% for training, 20% for testing
X_train, X_test, y_train, y_test = train_test_split(
    df["message"], df["target"],
    test_size=0.2, random_state=42, stratify=df["target"]
)

print("Training messages:", len(X_train))
print("Testing messages:", len(X_test))
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report, confusion_matrix

models = {
    "Naive Bayes": MultinomialNB(),
    "Logistic Regression": LogisticRegression(class_weight="balanced", max_iter=1000),
}

for name, classifier in models.items():
    model = make_pipeline(TfidfVectorizer(), classifier)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    print("\n=====", name, "=====")
    print(classification_report(y_test, predictions, target_names=["ham", "spam"]))
    print(confusion_matrix(y_test, predictions))
    import joblib

best_model = make_pipeline(
    TfidfVectorizer(),
    LogisticRegression(class_weight="balanced", max_iter=1000),
)
best_model.fit(X_train, y_train)
joblib.dump(best_model, "model.joblib")
print("\nModel saved")

# quick test
tests = [
    "Congratulations! You won a free prize. Call now to claim",
    "Are we meeting for lunch tomorrow?",
]
for text in tests:
    probability = best_model.predict_proba([text])[0][1]
    print(f"{probability:.0%} spam: {text}")