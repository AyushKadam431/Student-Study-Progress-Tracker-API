from sqlalchemy.orm import Session
from models.students import Students


def get_by_username(db : Session, user_name : str) -> Students :
    return db.query(Students).filter(
        Students.username.ilike(user_name.strip())
    ).first();

def add_student(db : Session, new_student : Students) :
    db.add(new_student)
    db.commit()
    db.refresh(new_student)