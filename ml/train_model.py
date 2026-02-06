import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Training data (Hindi + English)
texts = [
    "i am sad", "feeling low", "very depressed", "udaas hoon",
    "happy today", "feeling great", "maza aa raha hai", "badiya mood",
    "love mood", "romantic song", "pyar ho gaya",
    "relax chill", "peaceful", "sukoon",
    "party time", "dance", "crazy night"
]

labels = [
    "sad", "sad", "sad", "sad",
    "happy", "happy", "happy", "happy",
    "romantic", "romantic", "romantic",
    "chill", "chill", "chill",
    "crazy", "crazy", "crazy"
]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

# SAVE PROPER PICKLE FILES
with open("mood_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("✅ Model trained and saved successfully")
