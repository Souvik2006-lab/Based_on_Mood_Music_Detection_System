"""
Improved ML training — 100+ samples across 9 moods.
Still used as a secondary signal in detect_mood if needed.
Run: python ml/train_model.py  (from project root)
"""
import pickle, os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
import numpy as np

TEXTS = [
    # SAD
    "i am feeling very sad today", "i feel so low", "i am depressed",
    "feeling extremely down", "i am heartbroken", "i cried all night",
    "feeling lonely and empty", "no one understands me", "feeling hopeless",
    "i can't stop crying", "very upset today", "feeling blue today",
    "udaas hoon bahut", "dil dukha hua hai", "akela feel ho raha hoon",
    "bahut rona aa raha hai", "dil toot gaya", "bohot dukhi hoon",
    # HAPPY
    "i am so happy today", "feeling absolutely great", "life is amazing right now",
    "best day ever so excited", "feeling joyful and cheerful", "i am ecstatic",
    "feeling wonderful everything is perfect", "thrilled about the results",
    "bahut khush hoon aaj", "maza aa raha hai", "badiya feel ho rahi hai",
    "zabardast feeling hai", "shandar din hai aaj", "bohot achi feeling hai",
    # ROMANTIC
    "i am feeling so romantic", "thinking about my crush", "i miss you so much",
    "feeling in love deeply", "i love you with all my heart",
    "you make me feel special", "missing that person badly",
    "pyar ho gaya hai mujhe", "dil mein tum hi ho", "ishq mein hoon",
    "mohabbat feel ho rahi hai", "tumhari yaad aa rahi hai",
    # CHILL
    "just relaxing at home", "feeling super calm and peaceful",
    "chilling with lofi music", "laying back no stress",
    "serene peaceful evening", "taking it slow today", "vibing with music",
    "sukoon mein hoon", "aaram kar raha hoon", "shanti feel ho rahi hai",
    "aaraam se baitha hoon", "koi tension nahi",
    # CRAZY / PARTY
    "let's party tonight going crazy", "full dance party mode",
    "hype music time so energetic", "club night wild vibes",
    "feeling lit and pumped", "banger playlist needed",
    "pagal ho gaya party mein", "full masti time", "dhamaka karte hain",
    "dance karo bhai party time", "full on crazy mood aaj",
    # MOTIVATED
    "feeling motivated and focused", "ready to grind and hustle",
    "gym workout time let's go", "time to study and be productive",
    "feeling inspired and determined", "nothing can stop me success mode",
    "mehnat karo success milegi", "padhai karne ka mann hai",
    "josh mein hoon aaj", "kuch karna hai life mein",
    # ANGRY
    "i am so angry right now", "feeling furious and frustrated",
    "extremely irritated today", "i hate this feeling so mad",
    "fed up with everything rage", "cannot take it anymore angry",
    "bahut gussa aa raha hai", "naraaz hoon sabse", "krodh mein hoon",
    "bahut tang aa gaya hoon",
    # ANXIOUS
    "feeling very anxious today", "so much stress overwhelmed",
    "nervous and panicking about everything", "overthinking all night",
    "feeling uneasy and tense", "panic mode can't calm down",
    "bahut tension hai mujhe", "pareshan hoon bahut zyada",
    "bechain hoon fikar ho rahi hai", "darr lag raha hai",
    # NOSTALGIC
    "feeling nostalgic about old times", "missing childhood memories",
    "throwback to good old days", "old songs bring back memories",
    "wishing i could go back to the past", "reminiscing old days",
    "purane din yaad aa rahe hain", "woh din wapas chahiye",
    "bachpan ki yaadein aa rahi hain", "bahut yaad aa raha pehle ka time",
]

LABELS = (
    ["sad"] * 18 + ["happy"] * 14 + ["romantic"] * 12 +
    ["chill"] * 12 + ["crazy"] * 11 + ["motivated"] * 10 +
    ["angry"] * 10 + ["anxious"] * 10 + ["nostalgic"] * 10
)

assert len(TEXTS) == len(LABELS), f"Mismatch: {len(TEXTS)} texts vs {len(LABELS)} labels"

vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=1)
X = vectorizer.fit_transform(TEXTS)

model = LogisticRegression(max_iter=1000, C=2.0)
model.fit(X, LABELS)

# Cross-validation
scores = cross_val_score(model, X, LABELS, cv=3, scoring='accuracy')
print(f"✅ CV Accuracy: {np.mean(scores):.2f} ± {np.std(scores):.2f}")

out_dir = os.path.dirname(__file__)
with open(os.path.join(out_dir, "mood_model.pkl"), "wb") as f:
    pickle.dump(model, f)
with open(os.path.join(out_dir, "vectorizer.pkl"), "wb") as f:
    pickle.dump(vectorizer, f)

print("✅ Model and vectorizer saved to ml/")
