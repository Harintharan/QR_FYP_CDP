from flask import Flask, request, jsonify
import cv2, numpy as np, os
from skimage.metrics import structural_similarity as ssim

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# @app.route("/validate", methods=["POST"])
# def validate_qr():
#     # Expect an uploaded image file
#     if 'file' not in request.files:
#         return jsonify({"error": "No file uploaded"}), 400

#     file = request.files['file']
#     path = os.path.join(BASE_DIR, "output", "copies", "temp_scan.jpg")
#     file.save(path)

#     # --- Detection Logic ---
#     expected_path = os.path.join(BASE_DIR, "output", "originals", "qr_cdp.png")
#     if not os.path.exists(expected_path):
#         return jsonify({"error": "Original QR missing"}), 400

#     original = cv2.imread(expected_path, cv2.IMREAD_GRAYSCALE)
#     scanned = cv2.imread(path, cv2.IMREAD_GRAYSCALE)

#     scanned = cv2.resize(scanned, (original.shape[1], original.shape[0]))
#     score, _ = ssim(original, scanned, full=True)
#     verdict = "AUTHENTIC" if score >= 0.85 else "COPIED"

#     print(f"📥 /validate request received")
#     print(f"🔍 SSIM={score:.3f} → {verdict}")

#     return jsonify({
#         "ssim": round(score, 3),
#         "verdict": verdict
#     })


# @app.route("/validate", methods=["POST"])
# def validate_qr():
#     import cv2, numpy as np
#     from skimage.metrics import structural_similarity as ssim

#     # 1️⃣ Upload handling
#     if 'file' not in request.files:
#         return jsonify({"error": "No file uploaded"}), 400
#     file = request.files['file']

#     BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#     path = os.path.join(BASE_DIR, "output", "copies", "temp_scan.jpg")
#     file.save(path)

#     orig_path = os.path.join(BASE_DIR, "output", "originals", "qr_cdp.png")
#     if not os.path.exists(orig_path):
#         return jsonify({"error": "Original QR missing"}), 400

#     original = cv2.imread(orig_path, cv2.IMREAD_GRAYSCALE)
#     scanned = cv2.imread(path, cv2.IMREAD_GRAYSCALE)

#     # 2️⃣ Preprocessing — denoise, resize, equalize
#     scanned = cv2.resize(scanned, (original.shape[1], original.shape[0]))
#     original = cv2.GaussianBlur(original, (3,3), 0)
#     scanned = cv2.GaussianBlur(scanned, (3,3), 0)

#     # 3️⃣ Adaptive threshold → binary
#     original_bw = cv2.adaptiveThreshold(original, 255,
#                                         cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
#                                         cv2.THRESH_BINARY, 11, 2)
#     scanned_bw = cv2.adaptiveThreshold(scanned, 255,
#                                        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
#                                        cv2.THRESH_BINARY, 11, 2)

#     # 4️⃣ Crop main QR region automatically (largest contour)
#     def crop_qr(img):
#         cnts, _ = cv2.findContours(img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
#         if len(cnts) == 0:
#             return img
#         c = max(cnts, key=cv2.contourArea)
#         x, y, w, h = cv2.boundingRect(c)
#         return img[y:y+h, x:x+w]

#     original_crop = crop_qr(original_bw)
#     scanned_crop  = crop_qr(scanned_bw)

#     # Resize again to match
#     scanned_crop = cv2.resize(scanned_crop, (original_crop.shape[1], original_crop.shape[0]))

#     # 5️⃣ Structural similarity (spatial domain)
#     ssim_score, _ = ssim(original_crop, scanned_crop, full=True)

#     # 6️⃣ Frequency-domain (FFT) comparison
#     def fft_similarity(img1, img2):
#         f1 = np.fft.fftshift(np.fft.fft2(img1))
#         f2 = np.fft.fftshift(np.fft.fft2(img2))
#         mag1 = np.abs(f1)
#         mag2 = np.abs(f2)
#         # Normalize
#         mag1 = (mag1 - mag1.min()) / (mag1.max() - mag1.min() + 1e-8)
#         mag2 = (mag2 - mag2.min()) / (mag2.max() - mag2.min() + 1e-8)
#         return np.mean((mag1 - mag2) ** 2)  # Lower is better

#     fft_diff = fft_similarity(original_crop, scanned_crop)

#     # Combine metrics
#     verdict = "AUTHENTIC" if ssim_score >= 0.85 and fft_diff < 0.02 else "COPIED"

#     print(f"📥 /validate")
#     print(f"🔍 SSIM={ssim_score:.3f}, FFTdiff={fft_diff:.3f} → {verdict}")

#     return jsonify({
#         "ssim": round(ssim_score, 3),
#         "fft_diff": round(fft_diff, 3),
#         "verdict": verdict
#     })

@app.route("/validate", methods=["POST"])
def validate_qr():
    import cv2, numpy as np
    from skimage.metrics import structural_similarity as ssim

    # 1️⃣ Upload handling
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    file = request.files['file']

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(BASE_DIR, "output", "copies", "temp_scan.jpg")
    file.save(path)

    orig_path = os.path.join(BASE_DIR, "output", "originals", "qr_cdp.png")
    if not os.path.exists(orig_path):
        return jsonify({"error": "Original QR missing"}), 400

    original = cv2.imread(orig_path, cv2.IMREAD_GRAYSCALE)
    scanned = cv2.imread(path, cv2.IMREAD_GRAYSCALE)

    # 2️⃣ Preprocessing — denoise, resize, equalize
    scanned = cv2.resize(scanned, (original.shape[1], original.shape[0]))
    original = cv2.GaussianBlur(original, (3,3), 0)
    scanned = cv2.GaussianBlur(scanned, (3,3), 0)

    # 3️⃣ Adaptive threshold → binary
    original_bw = cv2.adaptiveThreshold(original, 255,
                                        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                        cv2.THRESH_BINARY, 11, 2)
    scanned_bw = cv2.adaptiveThreshold(scanned, 255,
                                       cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                       cv2.THRESH_BINARY, 11, 2)

    # 4️⃣ Crop main QR region automatically (largest contour)
    def crop_qr(img):
        cnts, _ = cv2.findContours(img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if len(cnts) == 0:
            return img
        c = max(cnts, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(c)
        return img[y:y+h, x:x+w]

    original_crop = crop_qr(original_bw)
    scanned_crop  = crop_qr(scanned_bw)

    # Resize again to match
    scanned_crop = cv2.resize(scanned_crop, (original_crop.shape[1], original_crop.shape[0]))

    # 🔄 5️⃣ Align scanned image to original using ORB keypoints
    def align_images(img1, img2):
        orb = cv2.ORB_create(500)
        keypoints1, descriptors1 = orb.detectAndCompute(img1, None)
        keypoints2, descriptors2 = orb.detectAndCompute(img2, None)
        if descriptors1 is None or descriptors2 is None:
            return img2
        matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
        matches = matcher.match(descriptors1, descriptors2)
        if len(matches) < 4:
            return img2
        # Sort and extract best 50 matches
        matches = sorted(matches, key=lambda x: x.distance)
        pts1 = np.float32([keypoints1[m.queryIdx].pt for m in matches[:50]]).reshape(-1, 1, 2)
        pts2 = np.float32([keypoints2[m.trainIdx].pt for m in matches[:50]]).reshape(-1, 1, 2)
        matrix, mask = cv2.findHomography(pts2, pts1, cv2.RANSAC, 5.0)
        if matrix is None:
            return img2
        aligned = cv2.warpPerspective(img2, matrix, (img1.shape[1], img1.shape[0]))
        return aligned

    scanned_aligned = align_images(original_crop, scanned_crop)

    # 6️⃣ Structural similarity (spatial domain)
    ssim_score, _ = ssim(original_crop, scanned_aligned, full=True)

    # 7️⃣ Frequency-domain (FFT) comparison
    def fft_similarity(img1, img2):
        f1 = np.fft.fftshift(np.fft.fft2(img1))
        f2 = np.fft.fftshift(np.fft.fft2(img2))
        mag1 = np.abs(f1)
        mag2 = np.abs(f2)
        mag1 = (mag1 - mag1.min()) / (mag1.max() - mag1.min() + 1e-8)
        mag2 = (mag2 - mag2.min()) / (mag2.max() - mag2.min() + 1e-8)
        return np.mean((mag1 - mag2) ** 2)

    fft_diff = fft_similarity(original_crop, scanned_aligned)

    # Combine metrics
    verdict = "AUTHENTIC" if ssim_score >= 0.80 and fft_diff < 0.02 else "COPIED"

    print(f"📥 /validate")
    print(f"🔍 SSIM={ssim_score:.3f}, FFTdiff={fft_diff:.3f} → {verdict}")

    return jsonify({
        "ssim": round(ssim_score, 3),
        "fft_diff": round(fft_diff, 3),
        "verdict": verdict
    })


    
    
    
@app.route("/", methods=["GET"])
def home():
    return '''
    <html>
    <head><title>QR Copy Detection</title></head>
    <body style="font-family:sans-serif">
        <h2>📱 Upload QR for Verification</h2>
        <form action="/validate" method="post" enctype="multipart/form-data">
            <input type="file" name="file" accept="image/*" capture="camera">
            <button type="submit">Upload & Verify</button>
        </form>
    </body>
    </html>
    '''


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
