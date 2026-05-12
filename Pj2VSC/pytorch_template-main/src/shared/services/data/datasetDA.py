import os
import sys
import numpy as np
from PIL import Image
from torch.utils.data import Dataset
from typing import Optional

sys.path.append(os.path.dirname(__file__))
from transforms import BaseTransformer


class MRIDataset(Dataset):
    def __init__(self, data_dir: str, transform: Optional[BaseTransformer] = None):
        self.data_dir = data_dir
        self.transform = transform

        self.samples = []
        self.labels = []

        classes = sorted(os.listdir(data_dir))
        for label, cls in enumerate(classes):
            cls_dir = os.path.join(data_dir, cls)
            for f in sorted(os.listdir(cls_dir)):
                if f.endswith(".png"):
                    self.samples.append(os.path.join(cls_dir, f))
                    self.labels.append(label)

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        x = np.array(Image.open(self.samples[idx]))
        y = self.labels[idx]

        if self.transform:
            x = self.transform(x)

        return x, y
    # sửa input directory chứa hình val.dir với train.dir