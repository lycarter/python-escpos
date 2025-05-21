#!/usr/bin/python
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

print("about to print")
printer.print_and_feed(n=1)
time.sleep(0.5)
printer.control("LF")
time.sleep(0.5)
printer.set(font="a", height=2, align="center", bold=True, double_height=True)
time.sleep(0.5)
printer.text("Delivery For:\n")
time.sleep(0.5)
printer.text("Stephanie Yu, 35H\n\n")
time.sleep(1.1)
printer.set(font="a", height=2, align="center", bold=True, double_height=False)
time.sleep(0.5)
printer.text("September 6, 2024\n\n\n")
time.sleep(0.5)

printer.set(font="a")
printer.text("Contents:\n\n")
time.sleep(0.5)

printer.text("aero-1.stl                          qty: 1\n")
time.sleep(0.5)
printer.text("aero-2.stl                          qty: 1\n\n")
time.sleep(0.5)
printer.text("total                            pieces: 2\n\n\n")
time.sleep(0.5)

printer.set(font="a", height=2, align="center", bold=True, double_height=False)
time.sleep(0.5)

printer.text("Thank you for using our printing services! Leave us a review!\n\n")
time.sleep(0.5)

printer.qr("https://m.me/landon1239?text=Print%20received!%0A%0A%3Cinsert%20photo%20of%20Dixie%20here%3E")
time.sleep(5.5)

print("printed section 1")
printer.cut()
time.sleep(5)
