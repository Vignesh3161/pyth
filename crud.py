
from sqlalchemy.orm import Session
from models import Student

# Create Student
def create_student(db: Session, student):
    db_student = Student(
        name=student.name,
        email=student.email,
        department=student.department
    )

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student


# Read All Students
def get_students(db: Session):
    return db.query(Student).all()


# Update Student
def update_student(db: Session, student_id: int, student):
    db_student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if db_student:
        db_student.name = student.name
        db_student.email = student.email
        db_student.department = student.department

        db.commit()
        db.refresh(db_student)

    return db_student


# Delete Student
def delete_student(db: Session, student_id: int):
    db_student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if db_student:
        db.delete(db_student)
        db.commit()

    return db_student
