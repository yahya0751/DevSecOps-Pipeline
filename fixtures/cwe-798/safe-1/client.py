"""CWE-798 safe 1: the same key is read from an environment variable."""
import os
import urllib.request

WEATHER_API_KEY = os.environ["WEATHER_API_KEY"]


def get_weather(city):
    req = urllib.request.Request(
        "https://api.example.com/weather/" + city,
        headers={"X-Api-Key": WEATHER_API_KEY},
    )
    return urllib.request.urlopen(req).read()
