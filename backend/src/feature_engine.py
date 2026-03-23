import numpy as np
from tqdm import tqdm
from tensorflow.keras.applications import (
    EfficientNetB7,
    ResNet152V2,
    DenseNet201,
    InceptionV3
)
from tensorflow.keras.layers import GlobalAveragePooling2D
from tensorflow.keras.models import Model
from .config_loader import load_config

# Load config
config = load_config()

IMG_SIZE = config.data.img_size
BATCH_SIZE = config.training.batch_size


# 🔹 Build feature extractor
def build_model(base_model):
    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    return Model(inputs=base_model.input, outputs=x)


# 🔹 Load all pretrained models (ONLY ONCE)
def load_models(models_dir=None):
    """
    Load CNN feature extractor models from the given folder.
    If models_dir is None, use default '../models/cnn_extractors'.
    """
    import os
    from tensorflow.keras.applications import (
        EfficientNetB7, ResNet152V2, DenseNet201, InceptionV3
    )

    if models_dir is None:
        models_dir = os.path.join(os.path.dirname(__file__), "../models/cnn_extractors")
        models_dir = os.path.abspath(models_dir)

    # Load pretrained models with ImageNet weights
    models = [
        EfficientNetB7(weights='imagenet', include_top=False, pooling='avg'),
        ResNet152V2(weights='imagenet', include_top=False, pooling='avg'),
        DenseNet201(weights='imagenet', include_top=False, pooling='avg'),
        InceptionV3(weights='imagenet', include_top=False, pooling='avg')
    ]

    # TODO: if you have saved weights in models_dir, load them here

    return models


# 🔹 Batch feature extraction
def extract_features(models, data):
    all_features = []

    for model in models:
        features = []

        for i in tqdm(range(0, len(data), BATCH_SIZE), desc="Extracting"):
            batch = data[i:i + BATCH_SIZE]
            preds = model.predict(batch, verbose=0)
            features.append(preds)

        all_features.append(np.concatenate(features, axis=0))

    return np.concatenate(all_features, axis=1)


# 🔹 Single image feature extraction (for API)
def extract_single(models, img):
    features = [model.predict(img, verbose=0) for model in models]
    return np.concatenate(features, axis=1)