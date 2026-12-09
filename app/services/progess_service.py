from sqlalchemy.orm import Session
from schemas.progress import StudentProgressResponse, SubjectProgressItem
from services import subject_service, topic_service

def get_student_progress(db : Session, student_id : int) -> StudentProgressResponse :

    subjects = subject_service.get_all_subject(db, student_id)

    total_subjects = len(subjects)
    completd_subjects = 0
    total_topics_all = 0
    completed_topics_all = 0
    remaining_days = 0
    breakdown : list[SubjectProgressItem] = []

    for subject in subjects:
        if subject.status == "completed" :
            completd_subjects += 1
        elif subject.deadline and subject.deadline.split()[0].isdigit():
            remaining_days += int(subject.deadline.split()[0])


        topics = topic_service.get_all_topics(db, student_id, subject.subject_name)
        sub_total = len(topics)
        sub_completed = 0
        for top in topics :
            if top.status == "completed" :
                sub_completed += 1

        total_topics_all += sub_total
        completed_topics_all += sub_completed

        if sub_total > 0 :
            sub_percentage = round(((sub_completed / sub_total) * 100), 2)
        else:
            sub_percentage = 100.0 if subject.status == "completed" else 0.0

        breakdown.append(
            SubjectProgressItem(
                subject_name=subject.subject_name,
                status=subject.status,
                deadline=subject.deadline,
                total_topics=sub_total,
                completed_topics=sub_completed,
                progess_percentage=sub_percentage
            )
        )

    overall_progess = (
        round(((completed_topics_all / total_topics_all) * 100), 2) if total_topics_all > 0 else 0.0
    )

    return StudentProgressResponse(
        overall_progress_percentage=overall_progess,
        total_subject=total_subjects,
        completed_subjects=completd_subjects,
        pending_subjects=total_subjects-completd_subjects,
        total_topics=total_topics_all,
        completed_topics=completed_topics_all,
        pending_topics=total_topics_all-completed_topics_all,
        remaining_days=remaining_days,
        subjects_breakdown=breakdown
    )