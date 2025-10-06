import os
import cv2

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(BASE_DIR, "output", "originals", "qr_cdp.png")
OUTPUT_DIR = os.path.join(BASE_DIR, "output", "copies")

def simulate_copy():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, "qr_copy.png")

    if not os.path.exists(INPUT_PATH):
        print("❌ Original QR not found! Run option 1 first.")
        return

    img = cv2.imread(INPUT_PATH, cv2.IMREAD_GRAYSCALE)
    blurred = cv2.GaussianBlur(img, (3, 3), 0)
    cv2.imwrite(output_path, blurred)
    print(f"📄 Simulated copy saved at: {output_path}")
