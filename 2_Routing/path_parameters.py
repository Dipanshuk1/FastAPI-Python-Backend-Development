from fastapi import FastAPI

app=FastAPI()

# path parameter
@app.get("/student/{student_id}")
def get_student(student_id: int):
    return {"student_id": student_id}

app.get("/emloyee/{employee_id}")
def get_employee(employee_id: int):
    return {"employee_id": employee_id}
