"""Generate a classic ding-dong doorbell sound as a WAV file."""
import struct
import wave
import math

SAMPLE_RATE = 44100


def generate_tone(freq, duration, volume=0.5, fade_out=True):
    """Generate a sine wave tone with optional fade-out."""
    samples = []
    n_samples = int(SAMPLE_RATE * duration)
    for i in range(n_samples):
        t = i / SAMPLE_RATE
        envelope = 1.0
        if fade_out:
            envelope = max(0, 1.0 - (i / n_samples) ** 0.5)
        # Main tone + soft harmonic for richness
        value = volume * envelope * (
            0.7 * math.sin(2 * math.pi * freq * t) +
            0.2 * math.sin(2 * math.pi * freq * 2 * t) +
            0.1 * math.sin(2 * math.pi * freq * 3 * t)
        )
        sample = int(max(-32767, min(32767, value * 32767)))
        samples.append(struct.pack('<h', sample))
    return b''.join(samples)


def generate_doorbell(filename="doorbell.wav"):
    """Generate a ding-dong doorbell sound."""
    ding_freq = 659.25  # E5 - the "ding"
    dong_freq = 523.25  # C5 - the "dong"

    ding = generate_tone(ding_freq, duration=0.6, volume=0.7)
    pause = b'\x00\x00' * int(SAMPLE_RATE * 0.08)  # short pause
    dong = generate_tone(dong_freq, duration=0.8, volume=0.65)
    tail_silence = b'\x00\x00' * int(SAMPLE_RATE * 0.3)  # silence at end

    audio_data = ding + pause + dong + tail_silence

    with wave.open(filename, 'w') as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        wav.writeframes(audio_data)

    print(f"Generated {filename}")


if __name__ == "__main__":
    generate_doorbell()
