import requests

def search_song(query):
    url = "https://itunes.apple.com/search"

    params = {
        "term": query,
        "media": "music",
        "limit": 5
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return []

    data = response.json()
    return data.get("results", [])
