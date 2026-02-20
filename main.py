from grove_lcd import *
import time

lcd = Grove_LCD()

lcd.setRGB(0, 255, 0)
lcd.setText("Funguje!\nGrove LCD")
