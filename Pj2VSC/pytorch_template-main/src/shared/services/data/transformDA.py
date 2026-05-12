import cv2
import numpy as np
from typing import Tuple
from abc import ABC, abstractmethod


class BaseTransformer(ABC):
    @abstractmethod
    def __init__(self):
        pass

    @abstractmethod
    def __call__(self, *args, **kwargs):
        pass


class Transformer(BaseTransformer):
    def __init__(self, target_size: Tuple[int, int] = (224, 224), do_augmentation=False):
        self.target_size = target_size
        self.do_augmentation = do_augmentation

    def _augment(self, x):
        if np.random.rand() > 0.5:
            x = np.fliplr(x)
        if np.random.rand() > 0.5:
            x = np.flipud(x)
        return x

    def _preprocess(self, x):
        x = cv2.resize(x, self.target_size)
        x = x.astype(np.float32) / x.max()  # normalize về [0, 1]
        x = np.expand_dims(x, axis=0)        # (H, W) -> (1, H, W) cho PyTorch
        return x

    def __call__(self, x):
        if self.do_augmentation:
            x = self._augment(x)
        x = self._preprocess(x)
        return x