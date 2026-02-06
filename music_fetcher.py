def fetch_music_links(mood):
    mood_query = mood.replace(" ", "+").lower()

    return {
        "hindi": {
            "youtube": {
                "title": "Open Hindi Songs on YouTube",
                "url": f"https://www.youtube.com/results?search_query=hindi+{mood_query}+songs"
            },
            "spotify": {
                "title": "Open Hindi Songs on Spotify",
                "url": f"https://open.spotify.com/search/hindi%20{mood_query}"
            },
            "jiosaavn": {
                "title": "Open Hindi Songs on JioSaavn",
                "url": f"https://www.jiosaavn.com/search/{mood_query}%20hindi"
            }
        },
        "english": {
            "youtube": {
                "title": "Open English Songs on YouTube",
                "url": f"https://www.youtube.com/results?search_query=english+{mood_query}+songs"
            },
            "spotify": {
                "title": "Open English Songs on Spotify",
                "url": f"https://open.spotify.com/search/{mood_query}"
            },
            "jiosaavn": {
                "title": "Open English Songs on JioSaavn",
                "url": f"https://www.jiosaavn.com/search/{mood_query}%20english"
            }
        }
    }
