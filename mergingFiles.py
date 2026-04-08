import os
import pandas as pd
import shutil

# --- CONFIGURATION ---
SNR_csv = './public_dataset_SNR/metadata_compiled.csv'
SSL_csv = './public_dataset_SSL/metadata_compiled.csv'
source_files = './public_dataset_SNR' 
output_dir = './master_dataset'
# ---------------------

os.makedirs(output_dir, exist_ok=True)

# 1. Load the data
print("Reading metadata files...")
df_SNR = pd.read_csv(SNR_csv)
df_SSL = pd.read_csv(SSL_csv)

# 2. Merge on UUID
# We take SNR from v2 and the full metadata from v3
master_df = pd.merge(df_SNR[['uuid', 'SNR']], df_SSL, on='uuid', how='inner')

# 3. Apply strict "Completeness" filters
print("Filtering for complete records...")

# A. Fixed fields that MUST exist for a valid demographic profile
# Note: Ensure these names match your CSV header exactly
fixed_required = ['gender', 'age', 'status', 'respiratory_condition', 'SNR', 'status_SSL']
final_subset = master_df.dropna(subset=fixed_required)

# B. "Any Expert" logic for v3
# In your CSV, experts are denoted by columns ending in _1, _2, _3, or _4
# We check the 'quality_n' columns as a proxy for an expert review taking place
expert_quality_cols = ['quality_1', 'quality_2', 'quality_3', 'quality_4']

# Filter: Keep only rows where at least one of these columns is NOT null
has_any_expert = final_subset[expert_quality_cols].notna().any(axis=1)
final_subset = final_subset[has_any_expert]

print(f"Found {len(final_subset)} files with full demographics, SNR, SSL, and expert labels.")

# 4. Save the new Master Metadata CSV
final_subset.to_csv(os.path.join(output_dir, 'master_metadata.csv'), index=False)

# 5. Copy the physical files
print("Copying files to master folder...")
success_count = 0
for uuid in final_subset['uuid']:
    json_name = f"{uuid}.json"
    webm_name = f"{uuid}.webm"
    
    found_pair = False
    # Check for JSON
    if os.path.exists(os.path.join(source_files, json_name)):
        shutil.copy(os.path.join(source_files, json_name), os.path.join(output_dir, json_name))
        found_pair = True
    
    # Check for WEBM
    if os.path.exists(os.path.join(source_files, webm_name)):
        shutil.copy(os.path.join(source_files, webm_name), os.path.join(output_dir, webm_name))
    
    if found_pair:
        success_count += 1

print(f"--- Finished ---")
print(f"Master metadata saved: {os.path.join(output_dir, 'master_metadata.csv')}")
print(f"Total pairs moved: {success_count}")