from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from core.db import get_db
from schemas.apiResponse import ApiResponse
from schemas.registerInput import RegisterInput
from services import auth_service

authRouter = APIRouter(prefix="/auth", tags=["Authentication"]) 


@authRouter.post("/login")
def login(form_data : OAuth2PasswordRequestForm = Depends(), db : Session = Depends(get_db)):
    return auth_service.authenticate_student(db, form_data.username, form_data.password)

@authRouter.post("/register", response_model = ApiResponse[None],status_code=201)
def register(registerInput_data : RegisterInput, db : Session = Depends(get_db)) :

    auth_service.register_student(db, registerInput_data)

    return ApiResponse(
        success=True,
        message="Student Registered Sucessfully.",
        data=None
    )