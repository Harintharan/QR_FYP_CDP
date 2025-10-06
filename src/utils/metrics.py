# src/utils/metrics.py
import numpy as np
import cv2
from skimage.metrics import structural_similarity as ssim

def compute_ssim_score(scanned_img, seed):
    h, w = scanned_img.shape
    np.random.seed(seed)
    expected = np.random.choice([0, 255], size=(h, w), p=[0.9, 0.1]).astype(np.uint8)
    expected = cv2.resize(expected, (w, h))
    score, _ = ssim(scanned_img, expected, full=True)
    return score
