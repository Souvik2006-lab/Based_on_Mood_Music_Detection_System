import csv
import os
from datetime import datetime

LOG_FILE = os.path.join(os.path.dirname(__file__), "mood_data.csv")


def log_mood(mood: str, confidence: int, user_input: str = ""):
    file_exists = os.path.isfile(LOG_FILE)
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "mood", "confidence", "input"])
        writer.writerow([datetime.now().isoformat(), mood, confidence, user_input])


def get_mood_history(limit: int = 10) -> list[dict]:
    if not os.path.isfile(LOG_FILE):
        return []
    rows = []
    try:
        with open(LOG_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row)
    except Exception:
        return []
    return rows[-limit:]


def get_mood_stats() -> dict:
    history = get_mood_history(limit=1000)
    stats = {}
    for row in history:
        mood = row.get("mood", "")
        stats[mood] = stats.get(mood, 0) + 1
    return stats
