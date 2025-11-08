import sounddevice as sd
from scipy.io.wavfile import write
import os

# Recording settings
fs = 44100  # Sample rate
seconds = 5  # Duration
device_index = 1  # Microphone index (from your list)

# Folder path
folder = "data/audio"
os.makedirs(folder, exist_ok=True)

# Find the next available filename (sample_1.wav, sample_2.wav, etc.)
existing_files = [f for f in os.listdir(folder) if f.startswith("sample_") and f.endswith(".wav")]
if existing_files:
    # Extract numbers from filenames
    nums = [int(f.split("_")[1].split(".")[0]) for f in existing_files if f.split("_")[1].split(".")[0].isdigit()]
    next_num = max(nums) + 1 if nums else 1
else:
    next_num = 1

save_path = os.path.join(folder, f"sample_{next_num}.wav")

# Record audio
print(f"🎙️ Recording for {seconds} seconds...")
recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1, dtype='int16', device=device_index)
sd.wait()

# Save recording
write(save_path, fs, recording)
print(f"✅ Saved recording: {save_path}")
