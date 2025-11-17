import time
import framebuf
import px2
from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from filefifo import Filefifo

I2c = I2C(1, scl=Pin(15), sda=Pin(14), freq=400000)
oled = SSD1306_I2C(128, 64, I2c)
oled.fill(0)
px2 = framebuf.FrameBuffer(px2.img, 16, 16, framebuf.MONO_VLSB)


fifo = Filefifo(10, name = "1.txt")
SF = 250
s = 2
samples_to_read = SF*s

data_max = fifo.get()
data_min = data_max
data_scaled = []

for i in range(1, samples_to_read):
    data = fifo.get()
    if data > data_max:
        data_max = data
    elif data < data_min:
        data_min = data
        
for i in range(499, SF*10):
    data = fifo.get()
    scaled = int(((data - data_min)/(data_max-data_min))*100)
    data_scaled.append(scaled)
    data_length = scaled
    oled.scroll(0, -8)
    oled.fill_rect(0, 56, 128, 8, 0)
    oled.text(f"{scaled:03}", 0, 56)
    oled.hline(30, 60, scaled, 1)
    oled.show()


    
        
    