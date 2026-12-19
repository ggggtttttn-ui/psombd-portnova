import numpy as np

fs = 250
duration = 20

t = np.arange(0, duration, 1 / fs)
signal = 0.02 * np.sin(2 * np.pi * 0.3 * t)

beats = [1, 2, 3, 4, 5, 6, 6.5, 7.5, 8.5, 9.5,
         10.5, 11.5, 12.5, 13.5, 14.5, 15.5,
         16.5, 17.5, 18.5]

for beat in beats:
    signal += 0.12 * np.exp(-((t - (beat - 0.2)) / 0.04) ** 2)
    signal -= 0.15 * np.exp(-((t - (beat - 0.04)) / 0.012) ** 2)
    signal += 1.0 * np.exp(-((t - beat) / 0.015) ** 2)
    signal -= 0.25 * np.exp(-((t - (beat + 0.04)) / 0.015) ** 2)
    signal += 0.3 * np.exp(-((t - (beat + 0.25)) / 0.07) ** 2)

np.savetxt("test_data/raw_signal.txt", signal, fmt="%.5f")

print("ECG test signal created")