from pydantic import BaseModel, EmailStr

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    age: int
    "course": str = Field(pattern="^(PCM|PCB|Commerce$)")

class StudentResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    age: int
    course: str

class StudentUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    age: int | None = None
    course: str | None = None

    
    class Config:
        from_attributes = True


