import numpy as np
import pandas as pd
import soundfile as sf
from scipy.signal import spectrogram

labels = pd.read_csv("data/train/labels.csv")
rows = []

for i, rec_id in enumerate(labels["recording_id"]):
    audio, rate = sf.read(f"data/train/recordings/{rec_id}.wav")
    freqs, times, spec = spectrogram(audio, rate, nperseg=256, noverlap=128)
    spec = np.log(spec + 1e-10)
    rows.append(np.concatenate([spec.mean(axis=1), spec.std(axis=1), spec.max(axis=1)]))
    if i % 1000 == 0:
        print(i, "clips done")

features = np.array(rows, dtype="float32")
np.save("data/features.npy", features)
print(features.shape)