from ultralytics import YOLO
from pathlib import Path

# ==============================
# MODEL PATH
# ==============================
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "AI_Model" / "best.pt"

# ==============================
# IMAGE PATH
# ==============================
IMAGE_PATH = BASE_DIR / "test_images" / "tank.jpg"

# ==============================
# OUTPUT FOLDER
# ==============================
OUTPUT_DIR = BASE_DIR / "test_images" / "results"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ==============================
# LOAD MODEL
# ==============================
model = YOLO(str(MODEL_PATH))

print("✅ Model loaded successfully!")
print("Classes:")
print(model.names)

# ==============================
# DETECTION
# ==============================
results = model.predict(
    source=str(IMAGE_PATH),
    save=True,
    project=str(OUTPUT_DIR),
    name="prediction",
    exist_ok=True,
    conf=0.25
)

print("\n✅ Detection completed!")

print("📁 Results saved at:")
print(OUTPUT_DIR / "prediction")