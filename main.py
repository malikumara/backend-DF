from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.connection import engine
from database.base import Base

from models.equipment import Equipment
from models.camera import Camera
from models.detection import Detection
from models.user import User

from routes.equipment import router as equipment_router
from routes.camera import router as camera_router
from routes.detection import router as detection_router
from routes.ai import router as ai_router
from routes.user import router as user_router


app = FastAPI()


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


Base.metadata.create_all(bind=engine)


app.include_router(equipment_router)
app.include_router(camera_router)
app.include_router(detection_router)
app.include_router(ai_router)
app.include_router(user_router)


@app.get("/")
def home():
    return {
        "message": "Military Equipment Detection Backend is Running 🚀"
    }


@app.get("/health")
def health():
    return {"status": "ok"}