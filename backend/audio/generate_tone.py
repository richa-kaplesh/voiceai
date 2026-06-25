import numpy as np
import soundfile as sf

fs = 16000
duration = 2.0
f = 440
A = 0.5
total_samples = int(duration * fs)
t = np.linspace(0, duration, num = total_samples)
x = A * np.sin(2*np.pi * f* t)

sf.write("tone.wav", x, fs)
print(f"Done — {total_samples} samples, {duration} seconds, {f} Hz tone")