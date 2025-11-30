# utils/preprocess.py
import cv2
import numpy as np

def preprocess_pil_image_pil_or_path(img_input, target_size=(224, 224), normalize=True):
    """
    Accepts either a file path or a PIL/OpenCV image array.
    Returns a 4D numpy array ready for model.predict: (1, H, W, C)
    """
    # If input is a path
    if isinstance(img_input, str):
        img = cv2.imread(img_input)
        if img is None:
            raise ValueError(f"Unable to read image at {img_input}")
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    else:
        # assume numpy array (RGB or BGR)
        img = img_input.copy()
        if img.shape[-1] == 3:  # likely RGB or BGR
            # if BGR (OpenCV), convert to RGB would be needed earlier
            pass

    img = cv2.resize(img, target_size, interpolation=cv2.INTER_AREA)
    img = img.astype("float32")
    if normalize:
        img /= 255.0

    # Some models expect channels-first; this uses channels-last (H,W,C)
    return np.expand_dims(img, axis=0)
