"""
Enhanced Mood Detector — multi-signal scoring engine.
Signals used (in order of priority):
  1. Emoji detection
  2. Exact phrase matching
  3. Weighted keyword scoring with negation & intensifier handling
  4. Confidence score returned alongside mood
"""

from recommender.mood_keywords import (
    KEYWORDS, PHRASE_MOOD_MAP, EMOJI_MOOD,
    NEGATIONS, INTENSIFIERS
)


def _extract_emojis(text: str) -> list[str]:
    return [ch for ch in text if ch in EMOJI_MOOD]


def _emoji_scores(text: str) -> dict:
    scores = {}
    for emoji in _extract_emojis(text):
        mood = EMOJI_MOOD[emoji]
        scores[mood] = scores.get(mood, 0) + 3   # emojis = strong signal
    return scores


def _phrase_scores(text: str) -> dict:
    scores = {}
    for mood, phrases in PHRASE_MOOD_MAP.items():
        for phrase in phrases:
            if phrase in text:
                scores[mood] = scores.get(mood, 0) + 5  # phrases = very strong
    return scores


def _keyword_scores(text: str) -> dict:
    scores = {}
    for mood, kw_dict in KEYWORDS.items():
        score = 0
        for keyword, weight in kw_dict.items():
            if keyword in text:
                score += weight
                # Negation check — reverses the meaning
                for neg in NEGATIONS:
                    if f"{neg} {keyword}" in text or f"{neg} feel {keyword}" in text:
                        score -= weight * 2
                # Intensifier boosts
                for intense in INTENSIFIERS:
                    if f"{intense} {keyword}" in text:
                        score += weight
        if score > 0:
            scores[mood] = score
    return scores


def detect_mood(user_input: str) -> tuple[str, int]:
    """
    Returns (mood_label, confidence_percent).
    confidence is 0-100, representing how sure the engine is.
    """
    text = user_input.lower().strip()

    # ── Combine all signals ──────────────────────────────────────────────────
    combined = {}

    emoji_s  = _emoji_scores(text)
    phrase_s = _phrase_scores(text)
    keyword_s = _keyword_scores(text)

    for mood, score in emoji_s.items():
        combined[mood] = combined.get(mood, 0) + score
    for mood, score in phrase_s.items():
        combined[mood] = combined.get(mood, 0) + score
    for mood, score in keyword_s.items():
        combined[mood] = combined.get(mood, 0) + score

    # ── Fallback ─────────────────────────────────────────────────────────────
    if not combined:
        return "chill", 30   # low-confidence fallback

    # ── Pick winner ──────────────────────────────────────────────────────────
    best_mood = max(combined, key=combined.get)
    best_score = combined[best_mood]
    total_score = sum(combined.values())

    confidence = min(100, int((best_score / max(total_score, 1)) * 100))
    # Boost confidence if only one mood scored
    if len(combined) == 1:
        confidence = min(100, confidence + 20)

    return best_mood, confidence


def get_mood_emoji(mood: str) -> str:
    MOOD_EMOJI = {
        "sad": "😢", "happy": "😊", "romantic": "💖",
        "chill": "😌", "crazy": "🔥", "motivated": "💪",
        "angry": "😡", "anxious": "😰", "nostalgic": "🥲",
    }
    return MOOD_EMOJI.get(mood, "🎵")


def get_mood_color(mood: str) -> str:
    MOOD_COLOR = {
        "sad": "#5b92e5",
        "happy": "#f7c948",
        "romantic": "#e8537a",
        "chill": "#43b89c",
        "crazy": "#ff6348",
        "motivated": "#8e44ad",
        "angry": "#e74c3c",
        "anxious": "#f39c12",
        "nostalgic": "#2ecc71",
    }
    return MOOD_COLOR.get(mood, "#888888")
