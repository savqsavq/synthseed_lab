import numpy as np

def calc_rms_peak(signal):
    rms = np.sqrt(np.mean(signal.astype(float) ** 2))
    peak = np.max(np.abs(signal))
    crest = round(peak / rms, 2)
    return round(rms, 2), int(peak), crest

def compare_arrays(a, b):
    a1 = np.mean(np.abs(a.astype(float)))
    a2 = np.mean(np.abs(b.astype(float)))
    s1 = np.std(a.astype(float))
    s2 = np.std(b.astype(float))
    return round(a1, 2), round(a2, 2), round(s1, 2), round(s2, 2)