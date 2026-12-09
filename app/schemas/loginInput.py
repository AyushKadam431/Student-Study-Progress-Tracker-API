from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Annotated, Literal

class LoginInput(BaseModel):
    username: str
    password: str