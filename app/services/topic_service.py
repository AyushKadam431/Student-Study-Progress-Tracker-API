from sqlalchemy.orm import Session
from repositories import subject_repo
from repositories import topic_repo
from schemas.topic import TopicReuestDto
from schemas.updateStatus import UpdateStatus
from fastapi import HTTPException, status
from models.students import Topics, Subjects

def get_all_topics(db : Session, student_id : int, subject_name : str) :
    subject = subject_repo.get_subject(db, student_id, subject_name)

    if not subject :
        raise HTTPException(
            status_code=404,
            detail="Subject Not Found"
        )
    return topic_repo.get_all_topics(db, subject)


def get_topic(db : Session, student_id : str, subject_name : str, topic_name : str) :
    subject = subject_repo.get_subject(db, student_id, subject_name)

    if not subject :
        raise HTTPException(
            status_code=404,
            detail="Subject Not Found"
    )
    topic =  topic_repo.get_topic_detail(db, subject, topic_name)
    if not topic :
        raise HTTPException(
            status_code=404,
            detail="Topic Not Found"
        )
    return topic

def update_parent_subject_after_TopicUpdate_or_add(db : Session, subject : Subjects) :
    all_Topics_after_updateorAdd = topic_repo.get_all_topics(db, subject)
    
    are_all_completed = True
    total_deadline = 0

    for Topic in all_Topics_after_updateorAdd :
        if not Topic.status == "completed" :
            are_all_completed = False
        total_deadline += int(Topic.deadline.split(" ")[0])

    if subject.deadline != total_deadline :
        subject.deadline = str(total_deadline) + " Days"

    if are_all_completed :
        subject.status = "completed"
    else :
        subject.status = "pending"   

    subject_repo.save_subject(db, subject)


def add_topic(db : Session, student_id : int, subjectName : str, topic : TopicReuestDto) :
    subject = subject_repo.get_subject(db, student_id, subjectName)

    if not subject :
        raise HTTPException(
            status_code=404,
            detail="Subject Not Found"
        )

    existing_topic =  topic_repo.get_topic_detail(db, subject, topic.topicName)
    if existing_topic :
        raise HTTPException(
            status_code=409,
            detail="Topic Already Exists"
        )

    new_topic =  Topics(
        topic_name = topic.topicName,
        deadline = topic.deadLine,
        status = topic.status,
        subject_id = subject.subject_id
    )
    added_topic =  topic_repo.add_topic(db, new_topic)

    update_parent_subject_after_TopicUpdate_or_add(db, subject)

    return added_topic


def update_topic(db : Session, student_id : int, subjectName : str, topicName : str, updated_data : UpdateStatus) :

    subject = subject_repo.get_subject(db, student_id, subjectName)
    if not subject :
        raise HTTPException(
            status_code=404,
            detail="Subject Not Found"
        )
    topic =  topic_repo.get_topic_detail(db, subject, topicName)
    if not topic :
        raise HTTPException(
            status_code=404,
            detail="Topic Not Found"
        )
    if updated_data.deadLine is None and updated_data.status is None :
        raise HTTPException(
            status_code=400,
            detail="Provide atleast one Deadline or Status to Update"
        )
    if updated_data.deadLine is not None :
        topic.deadline = updated_data.deadLine.strip().title()
    if updated_data.status is not None :
        topic.status = updated_data.status.strip()

    updated_topic =  topic_repo.save_topic(db, topic)

    update_parent_subject_after_TopicUpdate_or_add(db, subject)

    return updated_topic


def delete_topic(db : Session, student_id : int, subject_name : str, topic_name : str) -> None :
    subject = subject_repo.get_subject(db, student_id, subject_name)

    if not subject :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject Not Found."
        )
    topic = topic_repo.get_topic_detail(db, subject, topic_name)
    if not topic :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic Not Found."
        )
    
    topic_repo.delete_topic(db, topic)

    update_parent_subject_after_TopicUpdate_or_add(db, subject)