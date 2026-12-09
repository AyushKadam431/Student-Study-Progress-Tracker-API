from fastapi import APIRouter, Depends
from schemas.subject import SubjectResponseDto
from schemas.apiResponse import ApiResponse
from schemas.subject import SubjectRequestDto
from schemas.updateStatus import UpdateStatus
from core.db import get_db
from sqlalchemy.orm import Session
from services import subject_service
from core.security import get_current_student

subjectRouter = APIRouter(prefix="/student/subjects", tags=["subjects"])

@subjectRouter.get("/", response_model=ApiResponse[list[SubjectResponseDto]])
def get_all_Subjects(current_student : dict = Depends(get_current_student), db : Session = Depends(get_db)) :
    
    subjects =  subject_service.get_all_subject(db, current_student['student_id'])

    return ApiResponse(
        success=True,
        message="All Subjects Retrived Successfully.",
        data=subjects
    )

@subjectRouter.get("/{subject_name}", response_model=ApiResponse[SubjectResponseDto])
def get_by_subject(subject_name : str, current_student : dict = Depends(get_current_student), db : Session = Depends(get_db)) :
    subject = subject_service.get_subject(db, current_student['student_id'], subject_name)

    return ApiResponse(
        success=True,
        message="Subject Retrieved Successfully.",
        data=subject
    )

@subjectRouter.post("/", response_model=ApiResponse[SubjectResponseDto], status_code=201)
def add_subject(subject : SubjectRequestDto, current_student : dict = Depends(get_current_student), db:Session = Depends(get_db)) :
    subject = subject_service.add_subject(db, current_student['student_id'], subject)

    return ApiResponse(
        success=True,
        message="Subject Added Successfully.",
        data = subject
    )

@subjectRouter.put("/{subject_name}", response_model=ApiResponse[SubjectResponseDto])
def update_subject(subject_name : str, subject_status : UpdateStatus, current_student : dict = Depends(get_current_student), db : Session = Depends(get_db)) :
    updated_Subject = subject_service.update_subject(db, current_student['student_id'], subject_name, subject_status)

    return ApiResponse(
        success=True,
        message="Subject Updated Successfully.",
        data = updated_Subject
    )

@subjectRouter.delete("/{subject_name}", response_model=ApiResponse[None])
def delete_subject(subject_name : str, current_student : dict = Depends(get_current_student), db : Session = Depends(get_db)):

    subject_service.delete_subject(db, current_student['student_id'], subject_name)

    return ApiResponse(
        success=True,
        msessage = "Subject Deleted Succesfully.",
        data=None
    )