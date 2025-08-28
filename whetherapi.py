# whetherapi.py
import requests

city = input("Dear user, Enter city Name = ").strip()
url = f"https://api.weatherapi.com/v1/current.json?key=638ba7c08aa4460794393515231104&q={city}"

try:
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    data = r.json()
    print("Temperature (C):", data["current"]["temp_c"])
    print("Temperature (F):", data["current"]["temp_f"])
    print("Condition     :", data["current"]["condition"]["text"])
except Exception as e:
    print("Error:", e)
