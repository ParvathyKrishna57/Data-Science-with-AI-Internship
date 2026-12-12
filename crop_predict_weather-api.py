import requests

lat = 9.93121
lon = 76.2673

url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,rain"

response = requests.get(url)
data = response.json()

print("Temperature:", data["current"] ["temperature_2m"], "°C")
print("Humidity:", data["current"]["relative_humidity_2m"],"%")
print("Rain", data["current"]["rain"],"mm")