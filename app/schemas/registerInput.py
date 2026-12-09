from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Annotated, Literal

class RegisterInput(BaseModel):
    studentName: Annotated[str, Field(..., min_length=2, max_length=50)]
    username: Annotated[str, Field(..., min_length=3, max_length=30)]
    password: Annotated[str, Field(..., min_length=6)]