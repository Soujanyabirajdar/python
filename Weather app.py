"""Meridian — a terminal weather app using Open-Meteo (no API key needed)."""

import requests
import sys
from datetime import datetime

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
ACCENT = "\033[38;5;179m"   
BLUE = "\033[38;5;110m"
MUTED = "\033[38;5;245m"
WHITE = "\033[38;5;255m"

WEATHER_CODES = {
    0: ("Clear sky", "☀️"), 1: ("Mainly clear", "🌤️"), 2: ("Partly cloudy", "⛅"), 3: ("Overcast", "☁️"),
    45: ("Fog", "🌫️"), 48: ("Depositing fog", "🌫️"),
    51: ("Light drizzle", "🌦️"), 53: ("Drizzle", "🌦️"), 55: ("Dense drizzle", "🌧️"),
    61: ("Light rain", "🌧️"), 63: ("Rain", "🌧️"), 65: ("Heavy rain", "🌧️"),
    71: ("Light snow", "🌨️"), 73: ("Snow", "🌨️"), 75: ("Heavy snow", "❄️"),
    80: ("Rain showers", "🌦️"), 81: ("Rain showers", "🌧️"), 82: ("Violent showers", "⛈️"),
    95: ("Thunderstorm", "⛈️"), 96: ("Thunderstorm, hail", "⛈️"), 99: ("Severe storm", "⛈️"),
}


def geocode(city: str):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    resp = requests.get(url, params={"name": city, "count": 1}, timeout=10)
    resp.raise_for_status()
    results = resp.json().get("results")
    if not results:
        return None
    place = results[0]
    label = ", ".join(filter(None, [place.get("name"), place.get("admin1"), place.get("country")]))
    return place["latitude"], place["longitude"], label


def fetch_weather(lat: float, lon: float):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,apparent_temperature,relative_humidity_2m,weather_code,wind_speed_10m,wind_direction_10m",
    }
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()["current"]


def compass_direction(deg: float) -> str:
    dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    return dirs[round(deg / 45) % 8]


def render(label: str, current: dict):
    desc, icon = WEATHER_CODES.get(current["weather_code"], ("Unknown", "🌡️"))
    date_str = datetime.now().strftime("%A, %b %d")
    temp = round(current["temperature_2m"])
    feels = round(current["apparent_temperature"])
    humidity = current["relative_humidity_2m"]
    wind = round(current["wind_speed_10m"])
    wind_dir = compass_direction(current["wind_direction_10m"])

    width = 42
    top = f"╭{'─' * width}╮"
    bottom = f"╰{'─' * width}╯"

    def line(content=""):
        return f"│{content}{' ' * (width - len(content))}│"

    print(f"{ACCENT}{top}{RESET}")
    print(f"{ACCENT}│{RESET}{BOLD}{WHITE} {label:<{width-1}}{RESET}{ACCENT}│{RESET}")
    print(f"{ACCENT}│{RESET}{MUTED} {date_str:<{width-1}}{RESET}{ACCENT}│{RESET}")
    print(f"{ACCENT}│{RESET}{' ' * width}{ACCENT}│{RESET}")
    print(f"{ACCENT}│{RESET}  {icon}  {BOLD}{WHITE}{temp}°C{RESET}   {desc:<{width-14}}{ACCENT}│{RESET}")
    print(f"{ACCENT}│{RESET}{' ' * width}{ACCENT}│{RESET}")
    print(f"{ACCENT}│{RESET}{DIM}{'─' * width}{RESET}{ACCENT}│{RESET}")
    stats = f"  Feels {feels}°   Humidity {humidity}%   Wind {wind}km/h {wind_dir}"
    print(f"{ACCENT}│{RESET}{BLUE}{stats:<{width}}{RESET}{ACCENT}│{RESET}")
    print(f"{ACCENT}{bottom}{RESET}")


def main():
    city = " ".join(sys.argv[1:]).strip() if len(sys.argv) > 1 else input("City: ").strip()
    if not city:
        print("No city entered.")
        return

    location = geocode(city)
    if not location:
        print(f"Couldn't find '{city}'. Try another name.")
        return

    lat, lon, label = location
    try:
        current = fetch_weather(lat, lon)
    except requests.RequestException:
        print("Couldn't fetch weather. Check your connection and try again.")
        return

    render(label, current)


if __name__ == "__main__":
    main()