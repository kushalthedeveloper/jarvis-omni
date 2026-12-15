import os
import json
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write
from config import SAMPLE_RATE, RECORD_SECONDS, VOICE_PROFILE_PATH, VOICE_THRESHOLD
from voice_extract import extract_frequency_signature

def record_sample(filename: str = "temp_voice.wav", seconds: int = RECORD_SECONDS) -> str:
    audio = sd.rec(int(seconds * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype="float32")
    sd.wait()
    write(filename, SAMPLE_RATE, (audio * 32767).astype(np.int16))
    return filename

def enroll_owner(samples: int = 3) -> None:
    vectors = []
    for i in range(samples):
        input(f"Press Enter to record voice sample {i + 1}/{samples}...")
        wav = record_sample(f"enroll_{i}.wav")
        vectors.append(extract_frequency_signature(wav))
        os.remove(wav)
    master = np.mean(np.array(vectors), axis=0)
    master = master / np.linalg.norm(master)
    with open(VOICE_PROFILE_PATH, "w") as f:
        json.dump({"owner_vector": master.tolist()}, f)
    print("Owner frequency voiceprint enrolled.")

def verify_voice(wav_path: str) -> tuple[bool, float]:
    if not os.path.exists(VOICE_PROFILE_PATH):
        return False, 0.0
    with open(VOICE_PROFILE_PATH, "r") as f:
        owner = np.array(json.load(f)["owner_vector"])
    test = np.array(extract_frequency_signature(wav_path))
    score = float(np.dot(owner, test))
    return score >= VOICE_THRESHOLD, round(score, 4)

if __name__ == "__main__":
    enroll_owner()
