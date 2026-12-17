from fastapi import FastAPI, HTTPException
from pydantic_ import BaseModel

app=FastAPI()

students={
    "S001":{"name":"Ravi","marks":85,"grade":"A"},
    "S002":{"name":"Priya","marks":72,"grade":"B"},
    "S003":{"name":"Arjun","marks":91,"grade":"A+"},
}

class MarkSubmission(BaseModel):
    student_id: str
    marks : int
    subject : str 


@app.get("/student/{student_id}")
def get_student(student_id :str):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail=f"student with ID {student_id} does not exists"
        )
    return students[student_id]

@app.post("/submit-marks")
def submit_marks(submission: MarksSubmission):

    #error 1 student does not exists
    if submission.student_id not in students:
        raise HTTPException(
            status_code=404,
            detail=f"student with ID {submission.student_id} does not exists"
        )

    #error2 valid range