#!/usr/bin/python
"""Weather forecast example.

Adapted script from Adafruit
Weather forecast for Raspberry Pi w/Adafruit Mini Thermal Printer.
Retrieves data from OpenWeatherMap's API, prints current conditions and
forecasts for next two days.
Weather example using nice bitmaps.
Written by Adafruit Industries.  MIT license.
Adapted and enhanced for escpos library by MrWunderbar666

Icons taken from https://adamwhitcroft.com/climacons/
Check out his github: https://github.com/AdamWhitcroft/climacons
"""


import calendar
import json
import os
import time
from datetime import datetime
from urllib.request import urlopen

from escpos.printer import Serial

"""Set up the main pathing."""
this_dir, this_filename = os.path.split(__file__)
GRAPHICS_PATH = os.path.join(this_dir, "graphics/climacons_openweather/")

# Adapt to your needs
printer = Serial("/dev/tty.usbserial-2110")
time.sleep(0.5)

API_KEY = ""
LAT = "40.76075"
LONG = "-73.9992814"


def forecast_icon(idx):
    """Get right icon for forecast."""
    icon = data["list"][idx]["weather"][0]["icon"]
    image = GRAPHICS_PATH + icon + ".png"
    return image


def forecast(idx):
    """Dump one forecast line to the printer."""
    date = datetime.fromtimestamp(int(data["list"][idx]["dt"]))
    day = calendar.day_name[date.weekday()]
    lo = data["list"][idx]["main"]["temp_min"]
    hi = data["list"][idx]["main"]["temp_max"]
    cond = data["list"][idx]["weather"][0]["description"]
    print(date)
    print(day)
    print(lo)
    print(hi)
    print(cond)
    time.sleep(0.5)
    printer.set(font="a", height=2, align="left", bold=False, double_height=False)
    time.sleep(0.5)  # Sleep to prevent printer buffer overflow
    printer.text(day + " \n ")
    printer.text("\n")
    time.sleep(0.5)
    printer.image(forecast_icon(idx))
    time.sleep(5)
    printer.text("low " + str(lo))
    printer.text(deg)
    printer.text("\n")
    printer.text(" high " + str(hi))
    printer.text(deg)
    printer.text("\n")
    # take care of pesky unicode dash
    printer.text(cond)
    printer.text("\n \n")
    time.sleep(0.5)


def icon():
    """Get icon."""
    icon = data["currently"]["icon"]
    image = GRAPHICS_PATH + icon + ".png"
    return image


deg = " °F"  # Degree symbol on thermal printer, need to find a better way to use a proper degree symbol

# Actually get the forecast
url = "http://api.openweathermap.org/data/2.5/forecast?lat=" + LAT + "&lon=" + LONG + "&appid=" + API_KEY + "&units=imperial"
response = urlopen(url)
data = json.loads(response.read())

# Load sample forecast from sample_response.json
# with open(os.path.join(this_dir, "sample_response.json")) as f:
#     data = json.load(f)

print("about to print")
printer.print_and_feed(n=1)
time.sleep(0.5)
printer.control("LF")
time.sleep(0.5)
printer.set(font="a", height=2, align="center", bold=True, double_height=True)
time.sleep(0.5)
printer.text("Weather Forecast\n")
time.sleep(1.1)
printer.set(align="center")
time.sleep(0.5)
print("printed section 1")



# # Print current conditions
# printer.set(font="a", height=2, align="center", bold=True, double_height=False)
# printer.text("Current conditions: \n")
# printer.image(icon())
# printer.text("\n")

# printer.set(font="a", height=2, align="left", bold=False, double_height=False)
# temp = data["currently"]["temperature"]
# cond = data["currently"]["summary"]
# printer.text(temp)
# printer.text(" ")
# printer.text(deg)
# printer.text(" ")
# printer.text("\n")
# printer.text("Sky: " + cond)
# printer.text("\n")
# printer.text("\n")

# Print forecast
printer.set(font="a", height=2, align="center", bold=True, double_height=False)
time.sleep(0.5)
printer.text("Forecast: \n")
time.sleep(0.5)

print("printed section 2")

for i in range(0, data["cnt"]):
    print("printing forecast" + str(i))
    forecast(i)
    print("printed forecast" + str(i))
    time.sleep(1.1)
printer.cut()
# printer.control("LF")
time.sleep(5)
print("done")