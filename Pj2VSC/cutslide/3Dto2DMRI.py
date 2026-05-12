import nibabel as nib
import numpy as np
from PIL import Image
from pathlib import Path

input_path = "/mnt/data_lab513/adni/sMRI/raw_nii/003_S_4892/391604.nii.gz"
output_dir = Path("/home2/YYs3443/Project-2-/pytorch_template-main/src/shared/services/data/testMRI")
output_dir.mkdir(exist_ok=True)

img = nib.load(input_path)


image_id = Path(input_path).name.replace(".nii.gz", "").replace(".nii", "")

mid = img.shape[2] // 2
slice_2d = np.array(img.dataobj[:,:,mid])

Image.fromarray(slice_uint8).save(output_dir / f"{image_id}.png")