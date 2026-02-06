from recommender.mood_keywords import KEYWORDS

# Words that invert meaning
NEGATIONS = [
    "not", "never", "no", "nahi", "nahin", "na"
]

# Words that increase intensity
INTENSIFIERS = [
    "very", "too", "extremely", "bahut", "zyada", "bohot"
]

# Strong emotional phrases (sentence-level meaning)
PHRASE_MOOD_MAP = {
    "sad": [
        "not good", "not feeling good", "not okay", "not well",
        "feeling low", "feeling down", "mood is bad",
        "man acha nahi", "acha nahi lag raha",
        "feeling depressed", "i am sad", "very sad"
    ],

    "happy": [
        "feeling good", "very happy", "feeling great",
        "mood is good", "so happy", "bahut khush"
    ],

    "romantic": [
        "in love", "missing you", "love you",
        "feeling romantic", "dil se"
    ],

    "chill": [
        "just chilling", "relaxing", "no stress",
        "peaceful mood", "calm mind"
    ],

    "crazy": [
        "party time", "full party", "dance mood",
        "crazy mood", "wild night"
    ],

    "motivated": [
        "feeling motivated", "ready to work",
        "focus mode", "study mode", "grind time"
    ]
}


def detect_mood(user_input: str) -> str:
    text = user_input.lower().strip()

    # 1️⃣ Phrase-based meaning detection (HIGHEST PRIORITY)
    for mood, phrases in PHRASE_MOOD_MAP.items():
        for phrase in phrases:
            if phrase in text:
                return mood

    # 2️⃣ Keyword scoring with negation handling
    mood_scores = {}

    words = text.split()

    for mood, keywords in KEYWORDS.items():
        score = 0
        for keyword in keywords:
            if keyword in text:
                score += 1

                # Check negation near keyword → reverse meaning
                for neg in NEGATIONS:
                    if f"{neg} {keyword}" in text:
                        score -= 2

                # Intensifier boosts
                for intense in INTENSIFIERS:
                    if f"{intense} {keyword}" in text:
                        score += 2

        if score > 0:
            mood_scores[mood] = score

    # 3️⃣ Priority override (negative beats positive)
    if "sad" in mood_scores:
        return "sad"

    # 4️⃣ Pick strongest mood
    if mood_scores:
        return max(mood_scores, key=mood_scores.get)

    # 5️⃣ Smart fallback
    return "chill"
