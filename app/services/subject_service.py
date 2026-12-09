from sqlalchemy.orm import Session
from typing import List, Dict
from models.students import Subjects
from repositories import subject_repo
from fastapi import HTTPException, status
from schemas.subject import SubjectRequestDto
from schemas.updateStatus import UpdateStatus

def get_all_subject(db : Session, student_id : int) -> List[Subjects]:
    return subject_repo.get_all_by_student(db, student_id)

def get_subject(db : Session, student_id : int, subject_name : str) -> Subjects :
    subject = subject_repo.get_subject(db, student_id, subject_name)

    if not subject :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Subject Not Found")
    return subject



def add_subject(db : Session, student_id : int, subject : SubjectRequestDto) -> Subjects :
    existing_subject = subject_repo.get_subject(db, student_id, subject.subjectName)

    if existing_subject :
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, 
            detail="Subject Already Exists",
        )

    new_subject = Subjects(
        subject_name = subject.subjectName.strip().title(),
        deadline = subject.deadLine.strip().title(),
        status = subject.status.strip(),
        student_id = student_id
    )
    return subject_repo.add_subject(db, new_subject)



def update_subject(db: Session, student_id : int, subject_name: str, subject_status : UpdateStatus) -> Subjects:
    subject = subject_repo.get_subject(db, student_id, subject_name)
    if not subject :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject Not Found."
        )

    if subject_status.deadLine is None and subject_status.status is None :
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Proivde atleas one Deadline or Status to update"
        )

    if subject_status.deadLine is not None :
        subject.deadline = subject_status.deadLine.strip().title()
    if subject_status.deadLine is not None :
        subject.status = subject_status.status.strip()

    return subject_repo.save_subject(db, subject)


def delete_subject(db : Session, student_id : int, subject_name : str) -> None :
    subject = subject_repo.get_subject(db, student_id, subject_name)

    if not subject :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject Not Found."
        )
    subject_repo.delete_subject(db, subject)