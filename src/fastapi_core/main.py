from fastapi import FastAPI, HTTPException  # type:ignore
from pydantic import BaseModel  # type:ignore
from typing import List

app = FastAPI()

# Temporary in-memory database
students_db = []


# -------------------------------
# Pydantic Model
# -------------------------------
class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str


# Create Student


@app.post("/students", response_model=Student)
def create_student(student: Student):
    students_db.append(student)
    return student


# Get all Students


@app.get("/students", response_model=List[Student])
def get_students():
    return students_db


# get student by id


@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    for student in students_db:
        if student.id == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")


# update student


@app.put("/students/{student_id}", response_model=Student)
def update_student(student_id: int, updated_student: Student):
    for index, student in enumerate(students_db):
        if student.id == student_id:
            students_db[index] = updated_student
            return updated_student
    raise HTTPException(status_code=404, detail="Student not found")


# Delete student


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for index, student in enumerate(students_db):
        if student.id == student_id:
            students_db.pop(index)
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")
