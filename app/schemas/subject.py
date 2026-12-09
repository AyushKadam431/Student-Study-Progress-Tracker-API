from pydantic import BaseModel, Field, ConfigDict
from typing import Annotated, Optional, Literal


class SubjectRequestDto(BaseModel) :
    subjectName : Annotated[str, Field(..., description="Name of Subject", min_length=2, max_length=20)]
    deadLine : Annotated[Optional[str], Field(description="Deadline to cover subject", default=None, examples=['1 Day', '8 Days'])]
    status : Annotated[Literal['pending', 'completed'], Field(..., description="Status of completion of subject.", examples=['pending', 'completed'])]

class SubjectResponseDto(BaseModel) :
    subject_id : int
    subject_name: str
    deadline: Optional[str] = None
    status: str

    model_config = ConfigDict(from_attributes=True)