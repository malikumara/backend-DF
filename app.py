from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from ultralytics import YOLO
from pathlib import Path
import shutil
import uuid

# ==========================================
# PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "AI_Model" / "best.pt"

UPLOAD_DIR = BASE_DIR / "uploads"
RESULT_DIR = BASE_DIR / "results"

UPLOAD_DIR.mkdir(exist_ok=True)
RESULT_DIR.mkdir(exist_ok=True)

# ==========================================
# LOAD MODEL
# ==========================================

model = YOLO(str(MODEL_PATH))

print("✅ YOLO model loaded!")
print("Classes:", model.names)

# ==========================================
# FASTAPI
# ==========================================

app = FastAPI(
    title="Military Equipment Detection API",
    description="YOLO-based Military Equipment Detection System"
)

# ==========================================
# HOME
# ==========================================

@app.get("/")
def home():
    return {
        "status": "running",
        "message": "Military Equipment Detection API is working!"
    }

# ==========================================
# DETECTION
# ==========================================

@app.post("/detect")
async def detect(file: UploadFile = File(...)):

    # Unique filename
    filename = f"{uuid.uuid4()}_{file.filename}"

    input_path = UPLOAD_DIR / filename

    # Save uploaded image
    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Run YOLO detection
    results = model.predict(
        source=str(input_path),
        conf=0.25,
        save=True,
        project=str(RESULT_DIR),
        name="predictions",
        exist_ok=True
    )

    # --------------------------------------
    # Get detected objects
    # --------------------------------------

    detections = []

    for result in results:

        if result.boxes is not None:

            for box in result.boxes:

                class_id = int(box.cls[0])
                confidence = float(box.conf[0])

                detections.append({
                    "class": model.names[class_id],
                    "confidence": round(confidence, 3)
                })

    # --------------------------------------
    # Find output image
    # --------------------------------------

    output_image = RESULT_DIR / "predictions" / filename

    return {
        "success": True,
        "detections": detections,
        "image": f"/result/{filename}"
    }


# ==========================================
# RESULT IMAGE
# ==========================================

@app.get("/result/{filename}")
def get_result(filename: str):

    result_path = RESULT_DIR / "predictions" / filename

    if not result_path.exists():
        return {
            "error": "Result image not found"
        }

    return FileResponse(result_path)