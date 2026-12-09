from fastapi import APIRouter, Depends
from schemas.apiResponse import ApiResponse
from schemas.subTopic import SubTopicResponseDtop, subTopicRequestDto
from schemas.updateStatus import UpdateStatus
from sqlalchemy.orm import Session
from core.security import get_current_student
from core.db import get_db
from services import subTopic_service
from typing import List

subTopicRouter = APIRouter(prefix="/student/subjects/{subjectName}/topics/{topicName}/subTopics", tags=["subTopic"])

@subTopicRouter.get("/", response_model=ApiResponse[List[SubTopicResponseDtop]]) 
def get_all_subTopics(subjectName : str, topicName : str, db : Session = Depends(get_db), current_student : dict = Depends(get_current_student)) :

    subTopics = subTopic_service.get_all_subTopics(db, current_student['student_id'], subjectName, topicName)

    return ApiResponse(
        success=True,
        message="All Subtopic retrieved sucessfully,",
        data = subTopics
    )

@subTopicRouter.get("/{subTopicName}", response_model=ApiResponse[SubTopicResponseDtop])
def get_subTopic(subjectName : str, topicName : str, subTopicName : str, db : Session=Depends(get_db), current_student :dict = Depends(get_current_student)) :

    subTopic = subTopic_service.get_subTopic(db, current_student['student_id'], subjectName, topicName, subTopicName)

    return ApiResponse(
        success=True,
        message="All Subtopic retrieved sucessfully,",
        data = subTopic
    )



@subTopicRouter.post("/", response_model=ApiResponse[SubTopicResponseDtop], status_code=201)
def add_subTopic(subjectName : str, topicName : str, subTopic : subTopicRequestDto, db : Session=Depends(get_db), current_student :dict = Depends(get_current_student)) :

    subTopic = subTopic_service.add_subTopic(db, current_student['student_id'], subjectName, topicName, subTopic)

    return ApiResponse(
        success= True,
        message="Sub topic addedd Successfully.",
        data = subTopic
    )

    
@subTopicRouter.put("/{subTopicName}", response_model=ApiResponse[SubTopicResponseDtop])
def update_subTopic(subjectName : str, topicName : str, subTopicName : str, updated_data : UpdateStatus, db : Session=Depends(get_db), current_student :dict = Depends(get_current_student)) :
    subTopic = subTopic_service.update_subTopic(db, current_student['student_id'], subjectName, topicName, subTopicName, updated_data)

    return ApiResponse(
        success=True,
        message="Sub Topic Updated Successfully.",
        data = subTopic
    )

@subTopicRouter.delete("/{subTopicName}", response_model=ApiResponse[None])
def delete_subTopic(subjectName : str, topicName : str, subTopicName : str, db : Session =Depends(get_db), current_student : dict = Depends(get_current_student)) :

    subTopic_service.delete_subTopic(db, current_student['student_id'], subjectName, topicName, subTopicName)

    return ApiResponse(
        success=True,
        message="Sub Topic Deleted Successfully.",
        data=None
    )