import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
csv_filename = "dht22_data.csv"
data = pd.read_csv(csv_filename)

# Convert timestamp to datetime
data['Timestamp'] = pd.to_datetime(data['Timestamp'], format='%Y%m%d%H%M%S')

# Plot temperature and humidity
plt.figure(figsize=(10, 6))
plt.plot(data['Timestamp'], data['Temperature(C)'], label='Temperature (°C)')
plt.plot(data['Timestamp'], data['Humidity(%)'], label='Humidity (%)')

# Graph styling
plt.xlabel('Time')
plt.ylabel('Values')
plt.title('DHT22 Sensor Readings Over Time')
plt.legend()
plt.grid(True)
plt.tight_layout()

# Show the graph
plt.show()
