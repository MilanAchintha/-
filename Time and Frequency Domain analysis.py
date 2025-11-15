import serial
import numpy as np
import matplotlib.pyplot as plt
import time

# -----------------------------
# 1. Configure serial port
ser = serial.Serial('COM3', 115200)  # Replace 'COM3' with your Arduino port
time.sleep(2)  # wait for Arduino to reset

# -----------------------------
# 2. Parameters
fs = 1000          # Arduino sampling rate (Hz)
duration = 5       # seconds to read
num_samples = fs * duration

# Arrays to store data
AccX = np.zeros(num_samples)
AccY = np.zeros(num_samples)
AccZ = np.zeros(num_samples)
resultant = np.zeros(num_samples)

# -----------------------------
# 3. Read data from Arduino
print("Reading data...")
i = 0
while i < num_samples:
    try:
        line = ser.readline().decode('utf-8').strip()
        if line == '' or ',' not in line:
            continue
        values = line.split(',')
        if len(values) != 3:
            continue
        x, y, z = map(int, values)
        AccX[i] = x
        AccY[i] = y
        AccZ[i] = z
        # Compute resultant vibration
        resultant[i] = np.sqrt(x**2 + y**2 + z**2)
        i += 1
    except:
        continue

ser.close()
print("Data reading completed.")

# -----------------------------
# 4. Time-domain plot
plt.figure(figsize=(10,4))
plt.plot(resultant, label='Resultant Vibration')
plt.xlabel('Sample Number')
plt.ylabel('Acceleration (raw)')
plt.title('Time Domain Vibration')
plt.legend()
plt.grid()
plt.show()

# -----------------------------
# 5. Frequency-domain (FFT)
N = len(resultant)
resultant_demean = resultant - np.mean(resultant)
fft_vals = np.fft.rfft(resultant_demean)
fft_freq = np.fft.rfftfreq(N, 1/fs)
fft_mag = np.abs(fft_vals) / (N/2)  # Normalize magnitude

plt.figure(figsize=(10,4))
plt.plot(fft_freq, fft_mag)
plt.xlabel('Frequency (Hz)')
plt.ylabel('Magnitude')
plt.title('Frequency Domain (FFT) of Resultant Vibration')
plt.grid()
plt.xlim(0, fs/2)
plt.show()
