from machine import Pin, I2C

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)

print("Scanning I2C bus...")
devices = i2c.scan()

print("Found:", devices)
