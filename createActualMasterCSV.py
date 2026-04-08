import os
import pandas as pd

# Paths
tensor_dir = './mel_spectrograms_data/tensors'
original_metadata = './master_dataset/master_metadata.csv'
clean_metadata_path = './master_dataset/actual_master_metadata.csv'

# 1. Load original data
df = pd.read_csv(original_metadata)

# 2. Get the list of UUIDs we actually successfully processed
# (Stripping .npy from the filename)
processed_uuids = [f.replace('.npy', '') for f in os.listdir(tensor_dir) if f.endswith('.npy')]

# 3. Filter the dataframe to ONLY include those UUIDs
gold_df = df[df['uuid'].isin(processed_uuids)]

# 4. Save the new "Clean" version
gold_df.to_csv(clean_metadata_path, index=False)

print(f"--- Cleanup Complete ---")
print(f"Original entries: {len(df)}")
print(f"Successful tensors: {len(processed_uuids)}")
print(f"New 'Gold Standard' Actual Metadata saved at: {clean_metadata_path}")