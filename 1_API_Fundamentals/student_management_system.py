from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Student(BaseModel):
    name:str
    age:int
    course:str

students = [
    {
        "id": 1,
        "name": "Rahul",
        "age": 21,
        "course": "Python"
    },
    {
        "id": 2,
        "name": "Aman",
        "age": 22,
        "course": "Java"
    },
    {
            "id": 3,
            "name": "Aditi",
            "age": 24,
            "course": "C++"
        }
]

# REST API

@app.get("/students")
def All_Students():
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"]== student_id:
            return student
    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.post("/students", status_code=201)
def add_student(student: Student):
    new_student = {
        "id":len(students)+1
        **student.model_dump()
    }
    students.append(new_student)
    return new_student

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_data: Student):
    for student in students:
        if student["id"] == student_id:
            student.update(updated_data.model_dump())
            return student
    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return {
                "message": "Student deleted successfully"
            }
    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
