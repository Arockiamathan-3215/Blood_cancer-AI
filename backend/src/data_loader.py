import os
import cv2
import numpy as np
from src.config_loader import load_config

# Load config
config = load_config()

IMG_SIZE = config.data.img_size
CLASSES = config.data.classes


def load_data(datadir=None, categories=None):
    """
    Load images and labels from dataset directory
    """
    if datadir is None:
        datadir = config.data.path
    if categories is None:
        categories = CLASSES

    images = []
    labels = []

    if not os.path.exists(datadir):
        raise FileNotFoundError(f"Dataset path not found: {datadir}")

    for class_num, category in enumerate(categories):
        path = os.path.join(datadir, category)

        if not os.path.exists(path):
            print(f"[WARNING] Missing folder: {path}")
            continue

        for img_name in os.listdir(path):
            img_path = os.path.join(path, img_name)

            try:
                img = cv2.imread(img_path)

                if img is None:
                    print(f"[WARNING] Failed to load: {img_path}")
                    continue

                img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
                img = img / 255.0  # Normalize

                images.append(img)
                labels.append(class_num)

            except Exception as e:
                print(f"[ERROR] {img_path} -> {e}")

    return np.array(images, dtype=np.float32), np.array(labels, dtype=np.int32)