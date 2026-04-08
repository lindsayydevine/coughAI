import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from tqdm import tqdm
import librosa
import librosa.display

# --- CONFIGURATION ---
input_dir = './master_dataset'
base_output = './organized_spectrograms'
SR, DURATION, SEGMENT_LEN = 16000, 10, 2  # 10s total, split into 2s chunks
N_MELS, HOP_LENGTH = 128, 512
MAX_SAMPLES = SR * SEGMENT_LEN # 32,000 samples per chunk

metadata_file = os.path.join(input_dir, 'master_metadata.csv')
df = pd.read_csv(metadata_file)

def get_subfolder_path(row):
    """Generates a path based on demographic bins."""
    # Ensure folder names are string-safe and handle NaNs
    gender = str(row.get('gender', 'unknown')).lower()
    age = str(row.get('age', 'unknown'))
    # Clean boolean/status strings
    resp = "resp_yes" if row.get('respiratory_condition') == True else "resp_no"
    status_ssl = str(row.get('status_SSL', 'unknown')).lower() # Ground Truth bin
    
    return os.path.join(status_ssl, gender, age, resp)

print(f"Processing {len(df)} files into segments...")

for _, row in tqdm(df.iterrows(), total=len(df)):
    uuid = row['uuid']
    sub_path = get_subfolder_path(row)
    
    # Create specific directories for this row
    current_tensor_dir = os.path.join(base_output, 'tensors', sub_path)
    current_visual_dir = os.path.join(base_output, 'visuals', sub_path)
    os.makedirs(current_tensor_dir, exist_ok=True)
    os.makedirs(current_visual_dir, exist_ok=True)

    file_path = os.path.join(input_dir, f"{uuid}.webm")
    
    try:
        y, _ = librosa.load(file_path, sr=SR)
        
        # Pad to exactly 10 seconds if shorter
        total_target = SR * DURATION
        if len(y) < total_target:
            y = np.pad(y, (0, total_target - len(y)))
        else:
            y = y[:total_target]

        # Split into segments (5 segments if DURATION=10 and SEGMENT_LEN=2)
        for i, start_sample in enumerate(range(0, total_target, MAX_SAMPLES)):
            y_segment = y[start_sample : start_sample + MAX_SAMPLES]
            
            # Generate Mel Spectrogram
            S = librosa.feature.melspectrogram(y=y_segment, sr=SR, n_mels=N_MELS, hop_length=HOP_LENGTH)
            S_dB = librosa.power_to_db(S, ref=np.max)
            
            # Save Tensor
            segment_id = f"{uuid}_seg{i}"
            np.save(os.path.join(current_tensor_dir, f"{segment_id}.npy"), S_dB)
            
            # --- Visual Formatting (Clean for AI Labeling) ---
            plt.figure(figsize=(4, 4)) # Square aspect ratio often better for CNNs/AI
            plt.axis('off')            # Remove axes
            
            librosa.display.specshow(S_dB, sr=SR, hop_length=HOP_LENGTH, cmap='magma')
            
            # Save without whitespace or labels
            plt.savefig(
                os.path.join(current_visual_dir, f"{segment_id}.png"), 
                bbox_inches='tight', 
                pad_inches=0, 
                dpi=150
            )
            plt.close()

    except Exception as e:
        continue

print(f"\nProcessing complete. Files organized in: {base_output}")