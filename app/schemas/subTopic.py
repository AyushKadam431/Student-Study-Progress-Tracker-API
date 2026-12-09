from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Annotated, Literal

class subTopicRequestDto(BaseModel) :
    subTopicName : Annotated[str, Field(..., description="Name of subtopic under topic", min_length=2, max_length=50)]
    status : Annotated[Literal['pending', 'completed'], Field(..., description="Status of completion of sub topic.", examples=['pending', 'completed'])]
    deadLine : Annotated[Optional[str], Field(description="deadline to complete sub topic.", default=None, examples=['1 Day', '10 Days'])]

class SubTopicResponseDtop(BaseModel) :
    subtopic_id : int
    subtopic_name : str
    status : str
    deadline : Optional[str] = None

    model_config = ConfigDict(from_attributes=True)