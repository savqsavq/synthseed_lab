import numpy as np
import wave
import random

samplerate = 44100
duration = 3.5
base_freq = 110
partials = [1, 2, 3, 5]

t = np.linspace(0, duration, int(samplerate * duration))
signal = np.zeros_like(t)

for p in partials:
    amp = random.uniform(0.2, 0.6)
    signal += amp * np.sin(2 * np.pi * base_freq * p * t + random.random())

signal /= np.max(np.abs(signal))
signal = (signal * 32767).astype(np.int16)

with wave.open("seed.wav", "w") as f:
    f.setnchannels(1)
    f.setsampwidth(2)
    f.setframerate(samplerate)
    f.writeframes(signal.tobytes())

print("seed.wav created")

rms = np.sqrt(np.mean(signal.astype(float)**2))
peak = np.max(np.abs(signal))
crest = round(peak / rms, 2)
print("rms:", round(rms, 2), "peak:", peak, "crest factor:", crest)

alt_freqs = [220, 330, 440]
layers = []
for fval in alt_freqs:
    tone = np.sin(2 * np.pi * fval * t) * np.random.uniform(0.3, 0.6)
    layers.append(tone)

blend = np.mean(np.vstack(layers), axis=0)
blend /= np.max(np.abs(blend))
blend = (blend * 32767).astype(np.int16)

with wave.open("blend.wav", "w") as f:
    f.setnchannels(1)
    f.setsampwidth(2)
    f.setframerate(samplerate)
    f.writeframes(blend.tobytes())

print("blend.wav created")

fade = np.linspace(0, 1, len(t))
signal_fade = (signal * fade).astype(np.int16)
with wave.open("fadeout.wav", "w") as f:
    f.setnchannels(1)
    f.setsampwidth(2)
    f.setframerate(samplerate)
    f.writeframes(signal_fade.tobytes())

print("fadeout.wav created")

def analyze(arr):
    arrf = arr.astype(float)
    avg = np.mean(np.abs(arrf))
    std = np.std(arrf)
    return round(avg, 2), round(std, 2)

a1, s1 = analyze(signal)
a2, s2 = analyze(blend)
print("avg abs (seed vs blend):", a1, a2, "stds:", s1, s2)