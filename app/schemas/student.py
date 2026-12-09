from pydantic import BaseModel, Field
from typing import Annotated

class Student(BaseModel) :
    studentName : Annotated[str, Field(..., description="Name of Student", min_length=2, max_length=50)]
    