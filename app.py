from flask import Flask, render_template, request
from recommender.recommender import detect_mood
from music_fetcher import fetch_music_links
from analytics.mood_logger import log_mood

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    mood = None
    links = None

    if request.method == "POST":
        user_input = request.form.get("mood", "").strip()

        if user_input:
            mood = detect_mood(user_input)
            log_mood(mood)
            links = fetch_music_links(mood)

    return render_template("index.html", mood=mood, links=links)

if __name__ == "__main__":
    app.run(debug=True)
