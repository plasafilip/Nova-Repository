from grove_lcd import *
import time

lcd = Grove_LCD()

lcd.setRGB(0, 255, 0)
lcd.setText("LCD TEST\nFunguje?")
time.sleep(5)

lcd.setRGB(255, 0, 0)
lcd.setText("Barva OK?")
time.sleep(5)

lcd.setRGB(0, 0, 255)
lcd.setText("Hotovo")