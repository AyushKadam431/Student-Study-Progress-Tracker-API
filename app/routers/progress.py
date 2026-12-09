from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.db import get_db
from core.security import get_current_student
from schemas.apiResponse import ApiResponse
from schemas.progress import StudentProgressResponse
from services import progess_service

progressRouter = APIRouter(prefix="/student/progress", tags=["progress"])

@progressRouter.get("/", response_model=ApiResponse[StudentProgressResponse])
def get_progress(db : Session = Depends(get_db), current_student : dict = Depends(get_current_student)) :
    progress = progess_service.get_student_progress(db, current_student['student_id'])

    return ApiResponse(
        success=True,
        message="Student Progress Retrieved Succesfully.",
        data = progress
    )