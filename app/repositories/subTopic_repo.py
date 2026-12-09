from models.students import SubTopics, Topics
from sqlalchemy.orm import Session


def get_all_subTopics(db : Session, topic : Topics) :
    
    return db.query(SubTopics).filter(
        SubTopics.topic_id == topic.topic_id
    ).all()


def get_subTopic(db : Session, topic : Topics, subTopicName : str) :
    return db.query(SubTopics).filter(
        SubTopics.subtopic_name.ilike(subTopicName.strip()),
        SubTopics.topic_id == topic.topic_id
    ).first()

def add_subTopic(db : Session, new_subTopic : SubTopics) :
    db.add(new_subTopic)
    db.commit()
    db.refresh(new_subTopic)
    return new_subTopic


def save_subTopic(db : Session, updated_subTopic : SubTopics) :
    db.commit()
    db.refresh(updated_subTopic)
    return updated_subTopic

def delete_subTopic(db: Session, subTopic: SubTopics) -> None:
    db.delete(subTopic)
    db.commit()