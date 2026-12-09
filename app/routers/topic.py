from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from schemas.topic import TopicResponseDto, TopicReuestDto
from schemas.apiResponse import ApiResponse
from schemas.updateStatus import UpdateStatus
from core.db import get_db
from core.security import get_current_student
from services import topic_service
from typing import List


topicRouter = APIRouter(prefix="/student/subjects/{subjectName}/topics", tags=["topic"])



@topicRouter.get("/", response_model=ApiResponse[List[TopicResponseDto]])
def get_all_topics(subjectName : str, db : Session = Depends(get_db), current_student : dict = Depends(get_current_student)) :

    topics = topic_service.get_all_topics(db, current_student['student_id'], subjectName)

    return ApiResponse(
        success=True,
        message="All Topics Retrived Succesfully.",
        data=topics
    )




@topicRouter.get("/{topicName}", response_model=ApiResponse[TopicResponseDto])
def get_topic(subjectName : str, topicName : str, db: Session = Depends(get_db), current_student : dict = Depends(get_current_student)) :
    topic = topic_service.get_topic(db, current_student['student_id'], subjectName, topicName)

    return ApiResponse(
        success=True,
        message="Topic Details Retrived Succesfully.",
        data = topic
    )

@topicRouter.post("/", response_model=ApiResponse[TopicResponseDto], status_code=201)
def add_topic(subjectName : str, topic:TopicReuestDto, db : Session = Depends(get_db), current_student : dict = Depends(get_current_student)) :

    topic = topic_service.add_topic(db, current_student['student_id'], subjectName, topic)

    return ApiResponse(
        success=True,
        message="Topic Added Successfully.",
        data = topic
    )



@topicRouter.put("/{topicName}", response_model=ApiResponse[TopicResponseDto])
def update_topic(subjectName : str, topicName : str, update_data : UpdateStatus, db : Session = Depends(get_db), current_student : dict = Depends(get_current_student)) :

    topic = topic_service.update_topic(db, current_student['student_id'], subjectName, topicName, update_data)
    
    return ApiResponse(
        success=True,
        message="Topic Updated Successfully.",
        data = topic
    )    

@topicRouter.delete("/{topicName}", response_model=ApiResponse[None])
def delete_topic(subjectName : str, topicName : str, current_student : dict = Depends(get_current_student), db : Session = Depends(get_db)) :
    topic_service.delete_topic(db, current_student['student_id'], subjectName, topicName)

    return ApiResponse(
        success=True,
        message="Topic Deleted Succesfully.",
        data = None
    )