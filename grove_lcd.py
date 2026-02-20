# grove_lcd.py
# Driver for Grove RGB LCD v2.0

from machine import I2C, Pin
import time

# I2C adresy
LCD_TEXT_ADDR = 0x3e
LCD_RGB_ADDR = 0x62

class Grove_LCD:
    def __init__(self, i2c_bus=0, sda=2, scl=3):
        self.i2c = I2C(i2c_bus, scl=Pin(scl), sda=Pin(sda), freq=400000)
        self.init_lcd()

    def init_lcd(self):
        # Inicializace textového LCD
        self.textCommand(0x01)  # clear
        time.sleep_ms(50)
        self.textCommand(0x08 | 0x04)  # display on
        self.textCommand(0x28)  # 2 lines
        time.sleep_ms(50)

        # Inicializace RGB podsvícení
        self.setReg(0, 0)
        self.setReg(1, 0)
        self.setReg(0x08, 0xAA)

    # Ovládání registrů RGB
    def setReg(self, reg, data):
        self.i2c.writeto_mem(LCD_RGB_ADDR, reg, bytes([data]))

    # Nastavení barvy podsvícení
    def setRGB(self, r, g, b):
        self.setReg(0x04, r)
        self.setReg(0x03, g)
        self.setReg(0x02, b)

    # Odeslání příkazu LCD
    def textCommand(self, cmd):
        self.i2c.writeto_mem(LCD_TEXT_ADDR, 0x80, bytes([cmd]))

    # Nastavení textu (smazání displeje)
    def setText(self, text):
        self.textCommand(0x01)  # clear
        time.sleep_ms(50)

        row = 0
        col = 0

        for c in text:
            if c == '\n':
                row = 1
                col = 0
                self.textCommand(0xC0)  # druhý řádek
            else:
                self.i2c.writeto_mem(LCD_TEXT_ADDR, 0x40, bytes([ord(c)]))
                col += 1

    # Nastavení textu bez mazání displeje
    def setText_norefresh(self, text):
        row = 0
        col = 0

        for c in text:
            if c == '\n':
                row = 1
                col = 0
                self.textCommand(0xC0)
            else:
                self.i2c.writeto_mem(LCD_TEXT_ADDR, 0x40, bytes([ord(c)]))
                col += 1