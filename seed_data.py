"""Seed default users and cameras for development."""
from database.connection import SessionLocal, engine
from database.base import Base
from models.user import User
from models.camera import Camera
from models.detection import Detection
from models.equipment import Equipment
from authentication.hash import hash_password


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        users = [
            {
                "name": "Admin User",
                "email": "admin@meds.com",
                "password": "admin123",
                "role": "Admin",
            },
            {
                "name": "Field Operator",
                "email": "user@meds.com",
                "password": "user123",
                "role": "User",
            },
        ]

        for data in users:
            existing = db.query(User).filter(User.email == data["email"]).first()
            if existing:
                existing.name = data["name"]
                existing.password = hash_password(data["password"])
                existing.role = data["role"]
                existing.status = "Active"
            else:
                db.add(
                    User(
                        name=data["name"],
                        email=data["email"],
                        password=hash_password(data["password"]),
                        role=data["role"],
                        status="Active",
                    )
                )

        if db.query(Camera).count() == 0:
            cameras = [
                Camera(
                    name="Main Gate Camera",
                    location="Main Gate",
                    ip_address="192.168.1.101",
                    status="Active",
                ),
                Camera(
                    name="Perimeter Camera A",
                    location="North Perimeter",
                    ip_address="192.168.1.102",
                    status="Active",
                ),
                Camera(
                    name="Command Post Camera",
                    location="Command Post",
                    ip_address="192.168.1.103",
                    status="Standby",
                ),
            ]
            db.add_all(cameras)

        db.commit()
        print("Seed data applied successfully.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
