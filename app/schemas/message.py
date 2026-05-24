from pydantic import BaseModel,ConfigDict,Field
from datetime import datetime
from typing import Literal

class MessageResponse(BaseModel):

    id: int

    room: str

    username: str

    content: str

    created_at: datetime


    model_config=ConfigDict(from_attributes=True)

