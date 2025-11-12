import serial
import time
import csv


arduino_port = "/dev/cu.usbmodem1201"  
baud_rate = 9600
ser = serial.Serial(arduino_port, baud_rate, timeout=1)


csv_filename = "dht22_data.csv"

with open(csv_filename, mode="a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Temperature(C)", "Humidity(%)"])  

    while True:
        try:
            data = ser.readline().decode().strip()
            if data:
                values = data.split(",")  
                if len(values) == 2:
                    timestamp = time.strftime("%Y%m%d%H%M%S")
                    writer.writerow([timestamp, values[0], values[1]])
                    print(f"Logged: {timestamp}, {values[0]}°C, {values[1]}%")
            
            time.sleep(1) 
        except KeyboardInterrupt:
            print("Data collection stopped.")
            ser.close()
            break