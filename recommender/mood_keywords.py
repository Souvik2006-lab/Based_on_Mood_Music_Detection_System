"""
Enhanced mood keywords with Hinglish support, emoji mapping,
weighted scoring, and sub-mood categories.
"""

# ─── EMOJI → MOOD MAP ────────────────────────────────────────────────────────
EMOJI_MOOD = {
    "😢": "sad", "😭": "sad", "😞": "sad", "😔": "sad", "💔": "sad",
    "😿": "sad", "🥺": "sad", "😟": "sad",
    "😊": "happy", "😄": "happy", "😁": "happy", "🥳": "happy",
    "😃": "happy", "🎉": "happy", "😀": "happy", "🤩": "happy",
    "❤️": "romantic", "💖": "romantic", "💕": "romantic", "💘": "romantic",
    "😍": "romantic", "🥰": "romantic", "💑": "romantic", "💞": "romantic",
    "😌": "chill", "🧘": "chill", "🌿": "chill", "☕": "chill",
    "😴": "chill", "🌙": "chill", "🌊": "chill",
    "🔥": "crazy", "💃": "crazy", "🕺": "crazy", "🎊": "crazy",
    "🤪": "crazy", "😜": "crazy", "🎶": "crazy", "🎧": "crazy",
    "💪": "motivated", "🏋️": "motivated", "🚀": "motivated", "⚡": "motivated",
    "🎯": "motivated", "🏆": "motivated", "✊": "motivated",
    "😡": "angry", "🤬": "angry", "😤": "angry", "💢": "angry",
    "😰": "anxious", "😨": "anxious", "😧": "anxious",
    "🥲": "nostalgic", "😪": "nostalgic",
}

# ─── WEIGHTED KEYWORDS ───────────────────────────────────────────────────────
KEYWORDS = {
    "sad": {
        "sad": 2, "depressed": 3, "depression": 3, "crying": 3, "cry": 2,
        "heartbroken": 3, "heartbreak": 3, "broken": 2, "alone": 2,
        "lonely": 2, "loneliness": 2, "hopeless": 3, "grief": 3,
        "gloomy": 2, "miserable": 3, "upset": 2, "unhappy": 2,
        "melancholy": 3, "devastated": 3, "hurt": 2, "empty": 2,
        "numb": 2, "tearful": 2, "weeping": 2, "low": 1, "blue": 1,
        "udaas": 3, "dukhi": 3, "rona": 2, "tuta": 2, "toota": 2,
        "akela": 2, "akeli": 2, "dard": 2, "aansu": 2, "aansoo": 2,
    },
    "happy": {
        "happy": 2, "happiness": 2, "joyful": 3, "joy": 2, "cheerful": 2,
        "excited": 2, "elated": 3, "thrilled": 3, "ecstatic": 3,
        "delighted": 2, "great": 1, "awesome": 2, "wonderful": 2,
        "fantastic": 2, "amazing": 2, "good": 1, "glad": 2, "fun": 1,
        "khush": 2, "khushi": 2, "maza": 2, "mazza": 2, "maja": 2,
        "badiya": 2, "bariya": 2, "zabardast": 2, "shandar": 2, "bindaas": 2,
    },
    "romantic": {
        "romantic": 2, "love": 2, "lovesick": 3, "crush": 2, "missing": 2,
        "longing": 2, "affectionate": 2, "passionate": 2, "smitten": 3,
        "infatuated": 3, "adore": 2, "devoted": 2,
        "pyar": 2, "pyaar": 2, "ishq": 2, "mohabbat": 2, "dil": 1,
        "prem": 2, "chahat": 2, "yaad aa raha": 3,
    },
    "chill": {
        "chill": 2, "relaxed": 2, "relaxing": 2, "calm": 2, "peaceful": 2,
        "serene": 3, "tranquil": 3, "mellow": 2, "lofi": 2, "lo-fi": 2,
        "ambient": 2, "cozy": 2, "lazy": 1, "vibing": 2, "vibe": 1,
        "sukoon": 2, "aaram": 2, "shanti": 2, "chain": 2, "aaraam": 2,
    },
    "crazy": {
        "crazy": 2, "wild": 2, "hype": 2, "hyped": 2, "party": 2,
        "dance": 2, "dancing": 2, "club": 2, "dj": 2, "rave": 2,
        "turnt": 3, "lit": 2, "energetic": 2, "pumped": 2, "banger": 2,
        "pagal": 2, "mast": 2, "dhamaka": 2, "full masti": 3,
    },
    "motivated": {
        "motivated": 2, "motivation": 2, "focused": 2, "focus": 1,
        "grind": 2, "hustle": 2, "productive": 2, "study": 1,
        "workout": 2, "gym": 2, "running": 2, "ambitious": 2,
        "determined": 2, "inspired": 2, "goal": 1, "success": 1,
        "mehnat": 2, "kaam": 1, "padhai": 1, "josh": 2, "jazba": 2,
    },
    "angry": {
        "angry": 2, "anger": 2, "furious": 3, "frustrated": 2,
        "rage": 3, "annoyed": 2, "irritated": 2, "fed up": 2,
        "pissed": 2, "hate": 2, "mad": 2,
        "gussa": 2, "naraaz": 2, "krodh": 2, "tang": 2,
    },
    "anxious": {
        "anxious": 2, "anxiety": 2, "stressed": 2, "stress": 2,
        "nervous": 2, "worried": 2, "worry": 2, "panic": 3,
        "overwhelmed": 3, "tense": 2, "uneasy": 2, "overthinking": 3,
        "tension": 2, "darr": 2, "dar": 2, "ghabrana": 2,
        "pareshan": 2, "chinta": 2, "fikar": 2, "bechain": 2,
    },
    "nostalgic": {
        "nostalgic": 3, "nostalgia": 3, "memories": 2, "memory": 2,
        "throwback": 2, "childhood": 2, "past": 1, "remember when": 2,
        "yaadein": 3, "yaad": 2, "purana": 1, "bachpan": 2, "woh din": 2,
    },
}

PHRASE_MOOD_MAP = {
    "sad": [
        "not good", "not feeling good", "not okay", "not well", "not fine",
        "feeling low", "feeling down", "mood is bad", "bad mood",
        "man acha nahi", "acha nahi lag raha", "feeling depressed",
        "i am sad", "very sad", "dil toot gaya", "broken inside",
        "can't stop crying", "i want to cry",
    ],
    "happy": [
        "feeling good", "very happy", "feeling great", "mood is good",
        "so happy", "bahut khush", "maza aa raha", "life is good",
        "best day ever", "on top of the world", "feeling amazing",
    ],
    "romantic": [
        "in love", "missing you", "love you", "feeling romantic",
        "dil se", "miss you so much", "thinking of you",
        "love is in the air",
    ],
    "chill": [
        "just chilling", "relaxing", "no stress", "peaceful mood",
        "calm mind", "taking it easy", "vibing alone", "sukoon mein hoon",
    ],
    "crazy": [
        "party time", "full party", "dance mood", "crazy mood",
        "wild night", "full on party", "dj laga",
    ],
    "motivated": [
        "feeling motivated", "ready to work", "focus mode", "study mode",
        "grind time", "hustle hard", "gym mode", "time to grind",
        "let's go",
    ],
    "angry": [
        "so angry", "i am angry", "i'm mad", "really annoyed",
        "can't take it", "bahut gussa", "bahut naraaz",
    ],
    "anxious": [
        "so stressed", "very anxious", "overthinking again", "can't sleep",
        "panic attack", "bahut tension", "bahut pareshan",
    ],
    "nostalgic": [
        "missing old days", "feeling nostalgic", "throwback mood",
        "good old days", "purane din yaad aa rahe",
    ],
}

NEGATIONS = ["not", "never", "no", "nahi", "nahin", "na", "nope", "don't"]
INTENSIFIERS = ["very", "too", "extremely", "bahut", "zyada", "bohot", "so",
                "really", "absolutely", "totally", "super", "deeply"]
