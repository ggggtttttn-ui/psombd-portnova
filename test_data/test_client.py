import requests
import matplotlib.pyplot as plt
import numpy as np

URL = "http://127.0.0.1:8000/analyze"
FILE = "test_data/raw_signal.txt"

with open(FILE, "rb") as file:
    response = requests.post(URL, files={"file": file})

data = response.json()

if response.status_code != 200:
    print("Error:", data)
    exit()

raw = data["raw_signal"]
filtered = data["filtered_signal"]
events = data["detected_events"]

print("Detected extrasystoles:", data["calculated_features"]["extrasystoles_count"])
print("Prematurity index:", data["calculated_features"]["prematurity_index"])

plt.figure(figsize=(12, 5))
plt.plot(raw)
plt.title("Raw ECG signal")
plt.xlabel("Samples")
plt.ylabel("Amplitude")
plt.grid()
plt.show()

plt.figure(figsize=(12, 5))
plt.plot(filtered, label="Filtered ECG")

for event in events:
    plt.axvline(event["sample_index"], color="red", linestyle="--")

plt.title("Filtered ECG with detected extrasystoles")
plt.xlabel("Samples")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()
plt.show()