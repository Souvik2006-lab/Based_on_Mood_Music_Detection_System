"""
Music link generator — returns platform links with curated search queries
per mood for better, more accurate results.
"""

# Better search query per mood per language
MOOD_QUERIES = {
    "hindi": {
        "sad":       "hindi sad songs dil ke dard",
        "happy":     "hindi happy songs party khushi",
        "romantic":  "hindi romantic love songs",
        "chill":     "hindi chill lofi slow songs",
        "crazy":     "hindi party dance dj songs",
        "motivated": "hindi motivational workout songs",
        "angry":     "hindi angry rap songs",
        "anxious":   "hindi calming meditation songs stress relief",
        "nostalgic": "hindi old classic 90s retro songs",
    },
    "english": {
        "sad":       "sad emotional songs heartbreak",
        "happy":     "happy upbeat feel good songs",
        "romantic":  "romantic love songs slow",
        "chill":     "chill lofi relaxing vibes",
        "crazy":     "party hype club bangers",
        "motivated": "workout motivation gym songs",
        "angry":     "angry rap metal songs",
        "anxious":   "calming anxiety relief songs",
        "nostalgic": "nostalgic throwback 90s classics",
    }
}


def _encode(query: str) -> str:
    return query.replace(" ", "+")


def _spotify_encode(query: str) -> str:
    return query.replace(" ", "%20")


def fetch_music_links(mood: str) -> dict:
    mood = mood.lower().strip()

    links = {}
    for lang in ("hindi", "english"):
        q = MOOD_QUERIES[lang].get(mood, f"{lang} {mood} songs")
        links[lang] = {
            "youtube": {
                "title": f"YouTube — {lang.capitalize()} {mood.capitalize()} songs",
                "url": f"https://www.youtube.com/results?search_query={_encode(q)}",
            },
            "spotify": {
                "title": f"Spotify — {lang.capitalize()} {mood.capitalize()} songs",
                "url": f"https://open.spotify.com/search/{_spotify_encode(q)}",
            },
            "jiosaavn": {
                "title": f"JioSaavn — {lang.capitalize()} {mood.capitalize()} songs",
                "url": f"https://www.jiosaavn.com/search/{_spotify_encode(q)}",
            },
            "gaana": {
                "title": f"Gaana — {lang.capitalize()} {mood.capitalize()} songs",
                "url": f"https://gaana.com/search/{_spotify_encode(q)}",
            },
        }
    return links
