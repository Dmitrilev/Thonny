from machine import Pin
import time


class lamp:
    def __init__(self, delay, sw, led):
        self.delay = delay
        self.sw2 = Pin(sw, Pin.IN, Pin.PULL_UP)
        self.led3 = Pin(led, Pin.OUT)
        self.state = self.off
    
    def execute(self):
        self.state()
        
    def off(self):
        self.led3.off()
        time.sleep(self.delay)
        if not self.sw2():
            self.state = self.onw
        else:
            self.state = self.off
    
    def onw(self):
        time.sleep(self.delay)
        if not self.sw2():
            self.state = self.onw
        else:
            self.state = self.on
        
    
    def on(self):
        self.led3.on()
        time.sleep(self.delay)
        if self.sw2():
            self.state = self.on
        else:
            self.state = self.offw
    
    def offw(self):
        self.led3.off()
        time.sleep(self.delay)
        if self.sw2():
            self.state = self.off
        else:
            self.state = self.offw
    
asm = lamp(0.005, 7, 20)

while True:
    asm.execute()
    


    
    
        
        
            
        
        
        
        
