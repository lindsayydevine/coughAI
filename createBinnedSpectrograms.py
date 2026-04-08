import os
import shutil
from tqdm import tqdm

source_base = os.path.abspath('./organized_spectrograms/visuals')
target_base = os.path.abspath('./age_binned_spectrograms')

def get_age_bin(age_str):
    """Handles float-style strings like '23.0' and maps them to bins."""
    try:
        # 1. Convert to float first to handle the decimal point (e.g., "23.0" -> 23.0)
        # 2. Convert to int (23.0 -> 23)
        age = int(float(age_str))
        
        if 0 <= age <= 12:
            return "youth"
        elif 13 <= age <= 19:
            return "teen"
        elif 20 <= age <= 35:
            return "young_adult"
        elif 36 <= age <= 64:
            return "adult"
        elif age >= 65:
            return "elderly"
        else:
            return "age_unknown"
    except (ValueError, TypeError):
        return "age_error"

print(f"Re-binning from: {source_base}")

for root, dirs, files in os.walk(source_base):
    images = [f for f in files if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    if not images:
        continue
    
    rel_path = os.path.relpath(root, source_base)
    parts = rel_path.split(os.sep)

    # Check for our 4-level structure: status/gender/age/resp
    if len(parts) == 4:
        status, gender, age_val, resp = parts
        
        age_bin = get_age_bin(age_val)
        
        dest_dir = os.path.join(target_base, status, gender, age_bin, resp)
        os.makedirs(dest_dir, exist_ok=True)
        
        for f in images:
            shutil.copy2(os.path.join(root, f), os.path.join(dest_dir, f))

print(f"Done! The {target_base} folder should now contain all age groups.")