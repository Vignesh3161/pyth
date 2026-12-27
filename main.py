
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel

import models
import crud
from database import engine, SessionLocal

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Student Schema
class StudentCreate(BaseModel):
    name: str
    email: str
    department: str


# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE - Add Student
@app.post("/students")
def add_student(student: StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)


# READ - Get All Students
@app.get("/students")
def read_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


# UPDATE - Update Student
@app.put("/students/{student_id}")
def edit_student(
    student_id: int,
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    return crud.update_student(db, student_id, student)


# DELETE - Delete Student
@app.delete("/students/{student_id}")
def remove_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return crud.delete_student(db, student_id)
