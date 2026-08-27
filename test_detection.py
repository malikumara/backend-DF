from ultralytics import YOLO
import os

# Load trained model
model = YOLO("AI_Model/best.pt")

# Image for testing
IMAGE_PATH = "test.jpg"

# Check image exists
if not os.path.exists(IMAGE_PATH):
    print("❌ test.jpg not found!")
    print("Please put test.jpg inside the backend folder.")
    exit()

# Run detection
results = model.predict(
    source=IMAGE_PATH,
    conf=0.25,
    save=True,
    show=False
)

print("\n✅ Detection completed!")

for result in results:
    print("\nDetected objects:")

    for box in result.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])

        class_name = model.names[class_id]

        print(
            f"  {class_name} "
            f"Confidence: {confidence:.2f}"
        )

print("\n✅ Result saved in:")
print("runs/detect/predict/")