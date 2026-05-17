import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

df = pd.read_csv("../data/internships.csv")

df["label"] = df["description"].apply(
    lambda x: 1 if "fee" in x.lower() else 0
)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["description"])
y = df["label"]

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "security_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")
