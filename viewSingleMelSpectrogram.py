import numpy as np
import matplotlib.pyplot as plt
import librosa.display
import os

# Pick an index from 0 to 903
index = 10 
all_files = [f for f in os.listdir('./mel_spectrograms_data/tensors') if f.endswith('.npy')]
sample_path = os.path.join('./mel_spectrograms_data/tensors/', all_files[index])

# Load and Plot
data = np.load(sample_path)
plt.figure(figsize=(12, 5))
librosa.display.specshow(data, sr=16000, hop_length=512, x_axis='time', y_axis='mel', cmap='magma')
plt.colorbar(label='Decibels (dB)')
plt.title(f"Spectrogram for {all_files[index]}")
plt.show()