import os
import qrcode
from PIL import Image, ImageDraw
import numpy as np

# --- Base project directory ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output", "originals")

def generate_qr_with_cdp(data, seed=42):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, "qr_cdp.png")

    # Step 1: Create base QR
    qr = qrcode.QRCode(version=5, error_correction=qrcode.constants.ERROR_CORRECT_H)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("L")

    # Step 2: Add subtle CDP noise
    np.random.seed(seed)
    draw = ImageDraw.Draw(img)
    width, height = img.size
    for i in range(0, width, 2):
        for j in range(0, height, 2):
            if np.random.random() < 0.1:
                draw.point((i, j), fill=128)

    # Step 3: Save QR to absolute path
    img.save(output_path)
    print(f"✅ Saved QR with CDP at: {output_path}")
