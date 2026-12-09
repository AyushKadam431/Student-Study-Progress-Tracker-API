from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Annotated, Literal

class TopicReuestDto(BaseModel) :
    topicName : Annotated[str, Field(..., description="Name of topic under subject.", min_length=2, max_length=50)]
    deadLine : Annotated[Optional[str], Field(description="deadline to complete topic.", default=None, examples=['1 Day', '10 Days'])]
    status : Annotated[Literal['pending', 'completed'], Field(..., description="Status of completion of topic.", examples=['pending', 'completed'])]

class TopicResponseDto(BaseModel) :
    topic_id : int
    topic_name : str
    deadline : Optional[str] = None
    status : str

    model_config = ConfigDict(from_attributes=True)

