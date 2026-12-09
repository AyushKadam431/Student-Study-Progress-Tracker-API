from sqlalchemy.orm import Session
from repositories.subject_repo import get_subject
from repositories.topic_repo import get_topic_detail
from repositories import subTopic_repo
from repositories import topic_repo
from schemas.subTopic import subTopicRequestDto
from schemas.updateStatus import UpdateStatus
from models.students import SubTopics, Topics, Subjects
from services import topic_service
from fastapi import HTTPException, status

def get_all_subTopics(db : Session, student_id : int, subjectName : str, topicName : str) :

    subject = get_subject(db, student_id, subjectName)

    if not subject :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject Not Found."
        )

    
    topic = get_topic_detail(db, subject, topicName)

    if not topic :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic Not Found."
        )

    return subTopic_repo.get_all_subTopics(db, topic)


def get_subTopic(db : Session, student_id : int, subjectName : str, topicName : str, subTopicName : str) :
    subject = get_subject(db, student_id, subjectName)

    if not subject :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject Not Found."
        )

    topic = get_topic_detail(db, subject, topicName)
    if not topic :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic Not Found."
        )
    
    subTopic = subTopic_repo.get_subTopic(db, topic, subTopicName)
    if not subTopic :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="SubTopic Not Found."
        )

    return subTopic


def update_parent_topic_after_subTopicUpdate_or_add(db : Session, topic : Topics, subject : Subjects) :
    all_subTopics_after_updateorAdd = subTopic_repo.get_all_subTopics(db, topic)
    
    are_all_completed = len(all_subTopics_after_updateorAdd) > 0
    total_deadline = 0

    for subTopic in all_subTopics_after_updateorAdd :
        if subTopic.status != "completed" :
            are_all_completed = False
        if subTopic.deadline :
            total_deadline += int(subTopic.deadline.split(" ")[0])

    topic.deadline = f"{total_deadline} Days"

    if are_all_completed :
        topic.status = "completed"
    else :
        topic.status = "pending"   

    topic_repo.save_topic(db, topic)

    topic_service.update_parent_subject_after_TopicUpdate_or_add(db, subject)


def add_subTopic(db : Session, student_id : int, subjectName : str, topicName : str, subTopic : subTopicRequestDto) :
    subject = get_subject(db, student_id, subjectName)
    if not subject :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject Not Found."
        )
    
    topic = get_topic_detail(db, subject, topicName)
    if not topic :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic Not Found."
        )
        
    existing_subTopic = subTopic_repo.get_subTopic(db,topic, subTopic.subTopicName)
    if existing_subTopic :
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="SubTopic already Exists."
        )
    new_subTopic = SubTopics(
        subtopic_name = subTopic.subTopicName.strip().title(),
        deadline=subTopic.deadLine.strip().title(),
        status=subTopic.status.strip(),
        topic_id=topic.topic_id
    )

    added_subTopic =  subTopic_repo.add_subTopic(db, new_subTopic)

    update_parent_topic_after_subTopicUpdate_or_add(db, topic, subject)

    return added_subTopic



def update_subTopic(db : Session, student_id : int, subjectName : str, topicName : str, subTopicName : str, updated_data : UpdateStatus) :
    subject = get_subject(db, student_id, subjectName)
    if not subject :
        raise HTTPException(
            tatus_code=status.HTTP_404_NOT_FOUND,
            detail="Subject Not Found."
        )

    topic = get_topic_detail(db, subject, topicName)
    if not topic :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic Not Found."
        )

    subTopic = subTopic_repo.get_subTopic(db, topic, subTopicName)
    if not subTopic :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="SubTopic Not Found."
        )

    if updated_data.status is None and updated_data.deadLine is None :
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Provide atleast status or deadline to update"
        )
    
    if updated_data.deadLine is not None :
        subTopic.deadline = updated_data.deadLine.strip().title()
    if updated_data.status is not None :
        subTopic.status = updated_data.status.strip()


    updated_subTopic =  subTopic_repo.save_subTopic(db, subTopic)
    update_parent_topic_after_subTopicUpdate_or_add(db, topic, subject)
    return updated_subTopic


def delete_subTopic(db : Session, student_id : int, subject_name : str, topic_name : str, subTopic_name : str) :
    subject = get_subject(db, student_id, subject_name)
    if not subject:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject Not Found."
        )

    topic = topic_repo.get_topic_detail(db, subject, topic_name)
    if not topic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic Not Found."
        )

    subtopic = subTopic_repo.get_subTopic(db, topic, subTopic_name)
    if not subtopic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="SubTopic Not Found."
        )

    subTopic_repo.delete_subTopic(db, subtopic)

    # Recalculate parent Topic first, which then chains upward to recalculate parent Subject
    update_parent_topic_after_subTopicUpdate_or_add(db, topic, subject)