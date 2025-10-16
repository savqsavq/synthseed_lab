import numpy as np
import wave

samplerate = 44100
freq = 110
t = np.linspace(0, 2, samplerate * 2)
signal = (np.sin(2 * np.pi * freq * t) * 32767).astype(np.int16)

with wave.open("seed.wav", "w") as f:
    f.setnchannels(1)
    f.setsampwidth(2)
    f.setframerate(samplerate)
    f.writeframes(signal.tobytes())

print("waveform saved as seed.wav")