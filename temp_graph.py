import serial
import matplotlib.pyplot as plt
import time
import csv
import math
from datetime import datetime

arduino = serial.Serial(
    "/dev/cu.usbmodem1101", 9600, timeout=1
)
    
times = []  
temperatures = []
humidities = []
            
start = time.monotonic()
        
plt.ion()
fig, (ax1, ax2) = plt.subplots(2, 1)

file = open("readings.csv", "a", newline="")
writer = csv.writer(file)

while plt.fignum_exists(fig.number):
    line = ""
    if arduino.in_waiting:
        line = arduino.readline().decode(errors="ignore").strip()

    if line:
        try:
            temp, humi = map(float, line.split(","))
        except ValueError:
            continue

        if math.isnan(temp) or math.isnan(humi):
            continue

        writer.writerow([datetime.now().isoformat(timespec="seconds"), temp, humi])
        file.flush()
    
        times.append(time.monotonic() - start)
        temperatures.append(temp)
        humidities.append(humi)

        ax1.clear()
        ax2.clear()
   
        ax1.plot(times, temperatures, color="red")
        ax2.plot(times, humidities, color="blue")

        ax1.set_ylabel("Temperature (C)")
        ax2.set_ylabel("Humidity (%)")
        ax2.set_xlabel("Time (seconds)")

        ax1.grid()
        ax2.grid()

        fig.tight_layout()
    
    plt.pause(0.05)

arduino.close()
file.close()

