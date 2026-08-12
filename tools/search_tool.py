import requests


def search_web(query: str) -> str:
    url = "https://www.google.com/search"
    params = {"q": query}

    response = requests.get(
        url,
        params=params,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=10
    )

    if response.status_code != 200:
        return "Search failed."

    return response.text[:5000]