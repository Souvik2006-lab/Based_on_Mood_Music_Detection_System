from flask import Flask, render_template, request, jsonify
from recommender.recommender import detect_mood, get_mood_emoji, get_mood_color
from music_fetcher import fetch_music_links
from analytics.mood_logger import log_mood, get_mood_stats

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    mood = None
    confidence = 0
    links = None
    emoji = ""
    color = "#888"
    stats = get_mood_stats()

    if request.method == "POST":
        user_input = request.form.get("mood", "").strip()
        if user_input:
            mood, confidence = detect_mood(user_input)
            log_mood(mood, confidence, user_input)
            links = fetch_music_links(mood)
            emoji = get_mood_emoji(mood)
            color = get_mood_color(mood)

    return render_template(
        "index.html",
        mood=mood,
        confidence=confidence,
        links=links,
        emoji=emoji,
        color=color,
        stats=stats,
    )


@app.route("/api/detect", methods=["POST"])
def api_detect():
    """JSON API endpoint for mood detection."""
    data = request.get_json(force=True)
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "No text provided"}), 400
    mood, confidence = detect_mood(text)
    return jsonify({
        "mood": mood,
        "confidence": confidence,
        "emoji": get_mood_emoji(mood),
        "color": get_mood_color(mood),
        "links": fetch_music_links(mood),
    })


if __name__ == "__main__":
    app.run(debug=True)
