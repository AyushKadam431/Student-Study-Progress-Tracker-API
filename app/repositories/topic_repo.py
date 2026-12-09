from sqlalchemy.orm import Session
from models.students import Subjects
from models.students import Topics

def get_all_topics(db : Session, subject : Subjects) :
    return db.query(Topics).filter(
        Topics.subject_id == subject.subject_id
    ).all()

def get_topic_detail(db : Session, subject : Subjects, topicName : str) :
    return db.query(Topics).filter(
        Topics.subject_id == subject.subject_id,
        Topics.topic_name.ilike(topicName.strip())
    ).first()

def add_topic(db : Session, new_topic : Topics) :
    db.add(new_topic)
    db.commit()
    db.refresh(new_topic)
    return new_topic


def save_topic(db : Session, topic : Topics) :
    db.commit()
    db.refresh(topic)
    return topic

def delete_topic(db: Session, topic: Topics) -> None:
    db.delete(topic)
    db.commit()