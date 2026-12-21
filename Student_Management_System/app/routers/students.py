from fastAPI import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.models import Student
from app.schemas import StudentCreate, StudentResponse, StudentUpdate

router=APIRouter(
    prefix="/students",
    tags=["Students"]
)

@router.get("/",response_model=list[StudentResponse])
def get_student(db: Session = Depends(get_db)):
    students=db.query(Student).all()
    return students

@router.get("/{studnet_id}",response_model=StudentResponse)
def get_student(student_id=int, db:Session = Depends(get_db)):
    student=db.query(Student).filter(Student.id==student_id).first()
    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return student

@router.post("/",response_model=StudentResponse,status_code=201)
def create_student(student: StudentCreate,db: Session=Depends(get_db)):
    new_student=Student(
        name=student.name,
        email=student.email,
        age=student.age,
        course=student.course
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student

@router.patch("/{student_id}",response_model=StudentResponse)
def create_student(student_id=int, student_data: StudentUpdate, db: Session=Depends(get_db)):
