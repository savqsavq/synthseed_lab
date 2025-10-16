import numpy as np

def fade_out(signal):
    fade = np.linspace(0, 1, len(signal))
    faded = (signal * fade).astype(np.int16)
    return faded

def normalize(arr):
    arr = arr.astype(float)
    arr /= np.max(np.abs(arr))
    return (arr * 32767).astype(np.int16)