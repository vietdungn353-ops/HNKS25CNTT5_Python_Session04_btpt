from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

students = [
    {
        "full_name": "Existing Student",
        "email": "existing@gmail.com",
        "age": 20,
        "course": "python",
        "phone": "0987654321"
    }
]


class Student(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int = Field(..., gt=0)
    course: str = Field(..., min_length=1)
    phone: str = Field(..., min_length=10, max_length=10)


@app.post("/students")
def create_student(student: Student):

    for item in students:
        if item["email"] == student.email:
            raise HTTPException(
                status_code=400,
                detail="Email đã tồn tại trong hệ thống"
            )

    students.append(student.model_dump())

    return {
        "message": "Thêm học viên thành công",
        "student": student
    }
