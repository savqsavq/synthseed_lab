import numpy as np
import random

def generate_waveform(base_freq=110, duration=3.5, samplerate=44100, partials=None):
    if partials is None:
        partials = [1, 2, 3, 5]

    t = np.linspace(0, duration, int(samplerate * duration))
    signal = np.zeros_like(t)

    for p in partials:
        amp = random.uniform(0.2, 0.6)
        signal += amp * np.sin(2 * np.pi * base_freq * p * t + random.random())

    signal /= np.max(np.abs(signal))
    return (signal * 32767).astype(np.int16), samplerate, t

def layer_tones(freqs, t, amp_range=(0.3, 0.6)):
    layers = []
    for f in freqs:
        tone = np.sin(2 * np.pi * f * t) * np.random.uniform(*amp_range)
        layers.append(tone)
    blend = np.mean(np.vstack(layers), axis=0)
    blend /= np.max(np.abs(blend))
    return (blend * 32767).astype(np.int16)