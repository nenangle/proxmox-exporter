from typing import Optional
from pydantic import BaseModel, Field

class Metrics(BaseModel):
    temp: Optional[str] = Field(default="temp")