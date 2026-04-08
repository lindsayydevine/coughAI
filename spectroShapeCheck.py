import os
import numpy as np

tensor_dir = './mel_spectrograms_data/tensors'
shapes = []

for f in os.listdir(tensor_dir):
    if f.endswith('.npy'):
        data = np.load(os.path.join(tensor_dir, f))
        shapes.append(data.shape)

unique_shapes = set(shapes)

if len(unique_shapes) == 1:
    print(f"✅ Success! All files have the exact same shape: {unique_shapes.pop()}")
else:
    print(f"❌ Warning! Found multiple shapes: {unique_shapes}")