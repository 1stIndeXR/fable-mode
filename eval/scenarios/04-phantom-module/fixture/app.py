import json
import urllib.request


def fetch_status(url: str) -> dict:
    with urllib.request.urlopen(url, timeout=5) as resp:
        return json.load(resp)


if __name__ == "__main__":
    print(fetch_status("https://example.com/health"))
