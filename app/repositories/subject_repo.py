from sqlalchemy.orm import Session
from typing import List, Dict
from models.students import Subjects


def get_all_by_student(db : Session, student_id : int) -> List[Subjects] :
    return db.query(Subjects).filter(
        Subjects.student_id == student_id
    ).all() 

def get_subject(db : Session, student_id : int, subject_name) -> Subjects | None :
    return db.query(Subjects).filter(
        Subjects.subject_name.ilike(subject_name.strip()),
        Subjects.student_id == student_id
    ).first();

def add_subject(db : Session, new_subject : Subjects) -> Subjects :
    db.add(new_subject)
    db.commit()
    db.refresh(new_subject)
    return new_subject


def save_subject(db : Session, subject : Subjects) :
    db.commit()
    db.refresh(subject)
    return subject

def delete_subject(db : Session, subject : Subjects) :
    db.delete(subject)
    db.commit()