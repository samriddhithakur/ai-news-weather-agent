import json
from urllib.request import urlopen
from urllib.parse import quote
import xml.etree.ElementTree as ET
def get_news():
    print("\nFetching latest news... Please wait.")

    try:
        url = (
            "https://news.google.com/rss/search"
            "?q=India&hl=en-IN&gl=IN&ceid=IN:en"
        )

        with urlopen(url, timeout=20) as response:
            data = ET.fromstring(response.read())

        articles = data.findall(".//item")

        print("\n========== LATEST NEWS ==========")

        if not articles:
            print("No news articles found.")
            return

        for number, article in enumerate(articles[:5], start=1):
            title = article.findtext("title", "No title")
            date = article.findtext("pubDate", "Date unavailable")
            link = article.findtext("link", "")

            print(f"\n{number}. {title}")
            print("Published:", date)
            print("Link:", link)

        print("\n=================================")

    except Exception as error:
        print("Unable to fetch news.")
        print("Please check your internet connection.")
        print("Error:", error)

def get_weather():
    city = input("Enter city name: ").strip()

    if not city:
        print("Please enter a city name.")
        return

    try:
        # Step 1: Find the city coordinates
        geo_url = (
            "https://geocoding-api.open-meteo.com/v1/search"
            f"?name={quote(city)}&count=1&language=en"
        )

        with urlopen(geo_url, timeout=15) as response:
            location_data = json.loads(response.read())

        if not location_data.get("results"):
            print("City not found. Please try again.")
            return

        place = location_data["results"][0]
        latitude = place["latitude"]
        longitude = place["longitude"]

        # Step 2: Get current weather
        weather_url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={latitude}&longitude={longitude}"
            "&current=temperature_2m,relative_humidity_2m,"
            "apparent_temperature,weather_code,wind_speed_10m"
            "&timezone=auto"
        )

        with urlopen(weather_url, timeout=15) as response:
            weather_data = json.loads(response.read())

        current = weather_data["current"]

        # Step 3: Display weather
        conditions = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Foggy",
            48: "Foggy",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Heavy drizzle",
            61: "Light rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Light snowfall",
            73: "Moderate snowfall",
            75: "Heavy snowfall",
            80: "Rain showers",
            81: "Moderate rain showers",
            82: "Heavy rain showers",
            95: "Thunderstorm"
        }

        code = current["weather_code"]
        condition = conditions.get(code, "Other weather conditions")

        print("\n========== LIVE WEATHER ==========")
        print("City:", place["name"])
        print("Country:", place.get("country", ""))
        print("Temperature:", current["temperature_2m"], "°C")
        print("Feels like:", current["apparent_temperature"], "°C")
        print("Condition:", condition)
        print("Humidity:", current["relative_humidity_2m"], "%")
        print("Wind speed:", current["wind_speed_10m"], "km/h")
        print("Updated at:", current["time"])
        print("==================================")

    except Exception as error:
        print("Unable to fetch weather.")
        print("Please check your internet connection.")
        print("Error:", error)


print("================================")
print("     AI NEWS AND WEATHER AGENT")
print("================================")

name = input("Enter your name: ")
print("Welcome", name)

while True:
    print("\n1. Latest News")
    print("2. Weather Information")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        get_news()

    elif choice == "2":
        get_weather()

    elif choice == "3":
        print("Thank you for using my agent!")
        break

    else:
        print("Invalid choice. Please try again.")
    elif choice == "3":
        print("Thank you for using my agent!")
        break

    else:
        print("Invalid choice. Please try again.")
