from core.db import base
from sqlalchemy import Column, String, Integer, ForeignKey


class Students(base):
    __tablename__ = 'students'
    student_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_name = Column(String(30), nullable=False)
    username = Column(String(30), unique=True, nullable=False)
    password = Column(String(255), nullable=False)


class Subjects(base):
    __tablename__ = 'subjects'
    subject_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    subject_name = Column(String(30), nullable=False)
    deadline = Column(String(10), nullable=False)
    status = Column(String(10))
    student_id = Column(Integer, ForeignKey("students.student_id", ondelete="CASCADE"), nullable=False)


class Topics(base):
    __tablename__ = 'topics'
    topic_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    topic_name = Column(String(30), nullable=False)
    deadline = Column(String(10), nullable=False)
    status = Column(String(10))
    subject_id = Column(Integer, ForeignKey("subjects.subject_id", ondelete="CASCADE"), nullable=False)


class SubTopics(base):
    __tablename__ = 'subtopics'
    subtopic_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    subtopic_name = Column(String(30), nullable=False)
    deadline = Column(String(10), nullable=False)
    status = Column(String(10))
    topic_id = Column(Integer, ForeignKey("topics.topic_id", ondelete="CASCADE"), nullable=False)