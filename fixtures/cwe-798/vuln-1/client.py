"""CWE-798 vulnerable 1: an API key is written in the code. The key is fake."""
import urllib.request

WEATHER_API_KEY = "b2764b84125c61a132e06ae0cfa1e7ef"


def get_weather(city):
    req = urllib.request.Request(
        "https://api.example.com/weather/" + city,
        headers={"X-Api-Key": WEATHER_API_KEY},
    )
    return urllib.request.urlopen(req).read()
