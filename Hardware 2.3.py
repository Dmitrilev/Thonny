from machine import Pin, I2C

def execute():
    from filefifo import Filefifo

    fifo = Filefifo(10, name = "1.txt")
    SF = 250
    s = 2
    samples_to_read = SF*s

    data_first = fifo.get()
    data_max = data_first
    data_min = data_first


    for i in range(1, samples_to_read):
        data = fifo.get()
        if data > data_max:
            data_max = data
        elif data < data_min:
            data_min = data

    threshold = (data_max+data_min)/2

    data_previous = fifo.get()
    rises = []
    intervals = []

    for i in range(samples_to_read+1, SF*10+1):
        data = fifo.get()
        if data_previous < threshold and data > threshold:
            rises.append(i)
        data_previous = data

    for i in range(len(rises)-1):
        intervals.append(1/((rises[i+1] - rises[i])/250))
    print(sum(intervals)/len(intervals))
                  
button = Pin(8, Pin.IN, Pin.PULL_UP)
print("Task 2.3 - press SW1")

while button.value() != 0:
    pass
execute()