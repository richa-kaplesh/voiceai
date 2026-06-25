import numpy as np

# def compute_energy(chunk):
#     sum = 0
#     num_samples = len(chunk)
#     for i in chunk:
#         sum +=i**2 
#     mean = sum/num_samples
#     return mean
        
def compute_energy(chunk):
    return np.mean(chunk**2)

def is_speech(chunk, threshold):
    return compute_energy(chunk)>threshold

import soundfile as sf

audio, fs = sf.read("audio/tone.wav")
print(f"Total samples: {len(audio)}")
print(f"Sample rate: {fs}")

# test energy on the whole file
energy = compute_energy(audio)
print(f"Energy of tone: {energy}")

# test energy on silence (array of zeros)
silence = np.zeros(1600)  # 0.1 seconds of silence
print(f"Energy of silence: {compute_energy(silence)}")

chunk_size = int(fs * 0.02)
print(f"/nChunk Size : {chunk_size} samples")
print(f"/nTesting chunk by chunk:")

for i in range(0, len(audio), chunk_size):
    chunk = audio[i:i+chunk_size]
    result = is_speech(chunk, threshold=0.01)
    energy = compute_energy(chunk)
    print(f"Chunk{i//chunk_size}: energy={energy:.4f}, speech;={result}")