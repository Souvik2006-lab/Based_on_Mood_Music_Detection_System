# 🎧 Mood Music AI — Improved

A Flask web app that detects your mood from text (English + Hinglish) and recommends music across YouTube, Spotify, JioSaavn, and Gaana.

## What's Improved

| Area | Before | After |
|------|--------|-------|
| Mood categories | 6 | 9 (added angry, anxious, nostalgic) |
| Keywords | ~60 flat | 200+ weighted |
| Emoji detection | ❌ | ✅ |
| Confidence score | ❌ | ✅ (shown as ring) |
| Sad bias bug | ✅ (always won) | ❌ Fixed |
| Music platforms | 3 | 4 (added Gaana) |
| Search queries | Generic | Curated per mood |
| Analytics | Basic CSV | With confidence + input |
| JSON API | ❌ | ✅ `/api/detect` |
| UI | Basic | Animated, mood-colored |

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Open: http://localhost:5000

## API

```
POST /api/detect
Content-Type: application/json
{"text": "bahut udaas hoon aaj"}
```

## How Mood Detection Works

1. **Emoji scan** — each emoji maps to a mood (weight 3)
2. **Phrase match** — exact multi-word phrases (weight 5)
3. **Weighted keywords** — 200+ keywords with per-word weights
4. **Negation handling** — "not happy" correctly → not happy
5. **Intensifiers** — "bahut sad" → boosted score
6. **Confidence** — score % shown in UI ring
