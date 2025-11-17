from machine import Pin
import time

class Alarm:
    def __init__(self, delay, sw2, sw0, led1, led3):
        self.delay = delay
        self.button = Pin(sw2, Pin.IN, Pin.PULL_UP)
        self.alarm = Pin(sw0, Pin.IN, Pin.PULL_UP)
        self.lamp = Pin(led1, Pin.OUT)
        self.siren = Pin(led3, Pin.OUT)
        self.state = self.off
    
    def execute(self):
        self.state()
        
    def off(self):
        self.lamp.off()
        self.siren.off()
        time.sleep(self.delay)
        if not self.alarm():
            self.state = self.alarmon
        else:
            self.state = self.off
    
    def alarmon(self):
        self.lamp.on()
        self.siren.on()
        time.sleep(self.delay)
        if not self.alarm():
            if not self.button():
                if not self.alarm():
                    self.state = self.lampblinking
                else:
                    self.state = self.off
            else:
                self.state = self.alarmon
        else:
            self.state = self.lampon
        
    
    def lampblinking(self):
        self.siren.off()
        self.lamp.on()
        time.sleep(0.1)
        self.lamp.off()
        time.sleep(0.1)
        if self.alarm():
            self.state = self.off
        else:
            self.state = self.lampblinking
    
    def lampon(self):
        self.siren.off()
        self.lamp.on()
        time.sleep(self.delay)
        if self.button():
            self.state = self.lampon
        else:
            self.state = self.off
        

asm = Alarm(0.00001, 7, 9, 22, 20 )

while True:
    asm.execute()
        

        