import numpy as np
import librosa
from config import SAMPLE_RATE

def extract_frequency_signature(wav_path: str) -> list[float]:
    y, sr = librosa.load(wav_path, sr=SAMPLE_RATE)
    y, _ = librosa.effects.trim(y, top_db=25)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=26)
    delta = librosa.feature.delta(mfcc)
    centroid = librosa.feature.spectral_centroid(y=y, sr=sr)

    vec = np.concatenate([
        np.mean(mfcc, axis=1),
        np.std(mfcc, axis=1),
        np.mean(delta, axis=1),
        [np.mean(centroid)]
    ])
    norm = np.linalg.norm(vec)
    return (vec / norm).tolist() if norm > 0 else vec.tolist()
