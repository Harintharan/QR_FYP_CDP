# main.py
from src.generate_qr import generate_qr_with_cdp
from src.simulate_copy import simulate_copy
from src.detect_copy import detect_copy

if __name__ == "__main__":
    print("🔐 QR Copy Detection System")
    print("1️⃣ Generate CDP QR")
    print("2️⃣ Simulate Copy")
    print("3️⃣ Detect Original vs Copy")
    choice = input("Select (1/2/3): ")

    if choice == "1":
        generate_qr_with_cdp("Product ID: ABC123 | Batch: 09 | Date: 2025")
    elif choice == "2":
        simulate_copy()
    elif choice == "3":
        detect_copy(seed=42)

