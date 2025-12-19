from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import CountVectorizer

texts = [
    "restaurant food bill",
    "flight ticket travel",
    "office stationery purchase",
    "electricity bill"
]

labels = ["Food", "Travel", "Office", "Utilities"]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

def predict_category(text):
    return model.predict(vectorizer.transform([text]))[0]
