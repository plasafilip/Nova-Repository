import network
import urequests
import utime
import json
from machine import I2C, Pin
from lcd_i2c import Lcd_i2c

# -----------------------------
#  LOAD CONFIGURATION
# -----------------------------
def load_config():
    with open("CONFIGURATION.txt") as f:
        return json.load(f)

config = load_config()

SSID = config["wifi_ssid"]
PASSWORD = config["wifi_password"]
API_KEY = config["api_key"]

# -----------------------------
#  LCD INIT (I2C1 GP6/GP7)
# -----------------------------
i2c = I2C(1, scl=Pin(7), sda=Pin(6), freq=400000)
lcd = Lcd_i2c(i2c)

# -----------------------------
#  WIFI CONNECT
# -----------------------------
def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    lcd.clear()
    lcd.write("Connecting to\nWiFi...")

    wlan.connect(SSID, PASSWORD)

    timeout = 20
    while timeout > 0:
        if wlan.isconnected():
            return wlan
        utime.sleep(1)
        timeout -= 1

    return None

# -----------------------------
#  GET GEOLOCATION BY IP
# -----------------------------
def get_location():
    try:
        r = urequests.get("http://ip-api.com/json/")
        data = r.json()
        r.close()
        return data["lat"], data["lon"]
    except:
        return None, None

# -----------------------------
#  GET WEATHER FROM OWM
# -----------------------------
def get_weather(lat, lon):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
        r = urequests.get(url)
        data = r.json()
        r.close()

        if "main" not in data:
            return None

        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        hum = data["main"]["humidity"]

        return temp, desc, hum

    except:
        return None

# -----------------------------
#  MAIN LOOP
# -----------------------------
while True:

    wlan = connect_wifi()
    if not wlan:
        lcd.clear()
        lcd.write("WiFi error!\nRetrying...")
        utime.sleep(5)
        continue

    # Get location
    lat, lon = get_location()
    if lat is None:
        lcd.clear()
        lcd.write("Geo error!\nRetrying...")
        utime.sleep(5)
        continue

    # Show coordinates
    lcd.clear()
    lcd.write(f"Lat:{lat:.2f}\nLon:{lon:.2f}")
    utime.sleep(3)

    # Get weather
    weather = get_weather(lat, lon)
    if weather is None:
        lcd.clear()
        lcd.write("Weather error\nRetrying...")
        utime.sleep(5)
        continue

    temp, desc, hum = weather

    # Show weather
    lcd.clear()
    lcd.write(f"{temp:.1f}C {hum}%\n{desc[:16]}")

    # Wait 10 minutes
    for _ in range(600):
        utime.sleep(1)
        if not wlan.isconnected():
            break