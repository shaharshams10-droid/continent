from geopy.geocoders import Nominatim
from duckduckgo_search import DDGS
import time

def get_lat_lon(country):
    geolocator = Nominatim(user_agent="my_unique_app_1234")
    location = geolocator.geocode(country)
    if location:
        return str(location.latitude), str(location.longitude)
    return "0", "0"

def ask_duckduckgo(question):
    with DDGS() as ddgs:
        results = ddgs.text(question, max_results=1)
        for r in results:
            return r['body']
    return ""

def extract_continent_number(text):
    text = text.lower()
    if "asia" in text: return "1"
    if "australia" in text or "oceania" in text: return "2"
    if "europe" in text: return "3"
    if "africa" in text: return "4"
    if "antarctica" in text: return "5"
    if "north america" in text: return "6"
    if "south america" in text: return "7"
    return "0"

while True:
    try:
        with open("C:\\python\\continent\\country.txt", "r", encoding="utf-8") as f:
            country = f.read().strip()
        if country.lower() == "end":
            break

        lat, lon = get_lat_lon(country)
        continent_text = ask_duckduckgo(f"which continent is {country} in?")
        continent_number = extract_continent_number(continent_text)

        with open("C:\\python\\continent\\LonLat.txt", "w", encoding="utf-8") as f:
            f.write(lon + "\n")
            f.write(lat + "\n")

        with open("C:\\python\\continent\\backContinent.txt", "w", encoding="utf-8") as f:
            f.write(continent_number)

        time.sleep(5)

    except Exception as e:
        print("Error:", e)
        time.sleep(5)
