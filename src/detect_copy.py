import os
import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(BASE_DIR, "output", "copies", "qr_copy.png")

def detect_copy(seed=42, threshold=0.85):
    """Compare the copied QR against expected CDP pattern."""
    if not os.path.exists(INPUT_PATH):
        print("❌ No copied QR found! Run option 2 first.")
        return

    # Read grayscale image
    img = cv2.imread(INPUT_PATH, cv2.IMREAD_GRAYSCALE)
    if img is None:
        print("❌ Failed to read the QR copy image.")
        return

    h, w = img.shape
    np.random.seed(seed)

    # Generate expected noise pattern (same used in generation)
    expected = np.random.choice([0, 255], size=(h, w), p=[0.9, 0.1]).astype(np.uint8)
    expected = cv2.resize(expected, (w, h))

    # Structural Similarity Index
    score, _ = ssim(img, expected, full=True)
    verdict = "✅ ORIGINAL" if score >= threshold else "⚠️ COPIED"
    print(f"🔍 SSIM: {score:.4f} → {verdict}")
