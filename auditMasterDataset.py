import os
import pandas as pd

df = pd.read_csv('./master_dataset/master_metadata.csv')
folder_files = os.listdir('./master_dataset')

# Remove the .webm extension from filenames for comparison
actual_uuids = {f.replace('.webm', '') for f in folder_files if f.endswith('.webm')}
csv_uuids = set(df['uuid'])

missing = csv_uuids - actual_uuids

print(f"Total in CSV: {len(csv_uuids)}")
print(f"Total in Folder: {len(actual_uuids)}")
print(f"Ghost Files (Missing): {len(missing)}")

if len(missing) > 0:
    print(f"Sample of missing UUIDs: {list(missing)[:5]}")