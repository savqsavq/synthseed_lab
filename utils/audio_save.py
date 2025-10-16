import wave

def save_wave(filename, signal, samplerate=44100):
    with wave.open(filename, "w") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(samplerate)
        f.writeframes(signal.tobytes())
    print(filename, "created")