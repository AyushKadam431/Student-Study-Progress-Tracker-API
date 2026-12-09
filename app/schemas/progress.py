from pydantic import BaseModel


class SubjectProgressItem(BaseModel) :
    subject_name : str
    status : str
    deadline : str
    total_topics : int
    completed_topics : int
    progess_percentage : float


class StudentProgressResponse(BaseModel) :
    overall_progress_percentage : float
    total_subject : int
    completed_subjects : int
    pending_subjects : int
    total_topics: int
    completed_topics: int
    pending_topics: int
    remaining_days: int
    subjects_breakdown : list[SubjectProgressItem]