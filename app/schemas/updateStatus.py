from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Annotated, Literal

class UpdateStatus(BaseModel) :
    status : Annotated[Optional[Literal['pending', 'completed']], Field(description="Updated Status", default=None)]
    deadLine : Annotated[Optional[str], Field(description="Updated Deadline", default=None)]