# Military Equipment Detection System - Backend

## Project Overview

This project is the backend of the Military Equipment Detection System developed using FastAPI and PostgreSQL.

The backend is responsible for:

- User Authentication
- User Management
- Camera Management
- Detection Management
- Database Operations
- AI Model Integration (Future)
- REST APIs

---

## Technology Stack

- Python 3.11
- FastAPI
- SQLAlchemy
- PostgreSQL
- JWT Authentication
- Passlib (Password Hashing)
- Uvicorn

---

## Features

### Authentication
- User Registration
- User Login
- JWT Token Authentication
- Protected APIs

### User Management
- Add User
- View Users
- Update User
- Delete User

### Camera Management
- Add Camera
- View Cameras
- Update Camera
- Delete Camera

### Detection Management
- Add Detection
- View Detection History
- Update Detection
- Delete Detection

---

## Project Structure

backend/
│
├── authentication/
├── database/
├── models/
├── routes/
├── schemas/
├── uploads/
├── main.py
├── requirements.txt
├── README.md

---

## Run the Project

Create Virtual Environment

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Server

```bash
uvicorn main:app --reload
```

Swagger

http://127.0.0.1:8000/docs

---

## Current Status

- Equipment CRUD ✅
- Camera CRUD ✅
- Detection CRUD ✅
- User CRUD ✅
- JWT Authentication ✅
- Protected Routes ✅

AI Model Integration will be added separately.

---

Developed using FastAPI 