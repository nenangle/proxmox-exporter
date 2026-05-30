from typing import Optional, Literal
from pydantic import BaseModel, Field

class UsernamePasswordAuth(BaseModel):
    username: str
    password: str
    realm: Literal["pam", "pve"]
    new_format: Optional[str] = Field(default="1", serialization_alias="new-format")