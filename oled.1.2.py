import time
import framebuf
import px2
from machine import Pin, I2C
from ssd1306 import SSD1306_I2C

button7 = Pin(7, Pin.IN, Pin.PULL_UP)
button9 = Pin(9, Pin.IN, Pin.PULL_UP)

I2c = I2C(1, scl=Pin(15), sda=Pin(14), freq=400000)
oled = SSD1306_I2C(128, 64, I2c)

oled.fill(0)
px2 = framebuf.FrameBuffer(px2.img, 16, 16, framebuf.MONO_VLSB)

oled.fill(0)

y = 0
while True:
    ob = input()
    if y < 64:
        oled.text(ob, 0, y)
        oled.show()
        y += 8
    else:
        oled.scroll(0, -8)
        oled.fill_rect(0, 56, 128, 8, 0)
        oled.text(ob, 0, 56)
    oled.show()



        
        
    
            
            
        
        
        


