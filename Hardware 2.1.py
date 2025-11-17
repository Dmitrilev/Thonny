from filefifo import Filefifo
fifo = Filefifo(10, name = "1.txt")

SF = 250
s = 4
samples_to_read = SF*s


peaks = []
data_previous = fifo.get()
data_current = 0

slope_current = 0
slope_previous = None


 
for i in range(samples_to_read):
    if fifo.has_data():
        data_current = fifo.get()
        slope_current = data_current - data_previous
        if slope_previous is not None:
            if slope_current < 0 and slope_previous >= 0:
                peaks.append([i, data_previous])     
        slope_previous = slope_current
        data_previous = data_current

for i in range(len(peaks)-1):
    interval = peaks[i+1][0] - peaks[i][0]
    time = interval/250
    frequency = 1/time
    print(f"Interval {i+1}: {interval} samples, {time} seconds, {frequency} Hz")
    
    
    
        