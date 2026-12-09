from sqlalchemy.orm import Session
from repositories import student_repo
from schemas.registerInput import RegisterInput
from models.students import Students
from fastapi import HTTPException
from core.security import verify_password, create_token, hash_password

def authenticate_student(db : Session, username : str, password : str) -> dict :
    student = student_repo.get_by_username(db, username)

    if not student or not verify_password(password, student.password) :
        raise HTTPException(status_code=401, detail="Invalid username or Password")

    token = create_token({"sub" : student.username, "student_id" : student.student_id})
    return {"access_token" :token, "token_type" : "bearer"}



def register_student(db : Session, registerInput_data : RegisterInput) :
    student = student_repo.get_by_username(db, registerInput_data.username)

    if student :
        raise HTTPException(status_code=409, detail="Username already Exists.")

    new_student = Students(
        student_name=registerInput_data.studentName.strip().title(),
        username=registerInput_data.username.strip(),
        password=hash_password(registerInput_data.password.strip())
    )

    student_repo.add_student(db, new_student)