from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ResumeBase(BaseModel):
    original_filename: str

class ResumeCreate(ResumeBase):
    file_path: str
    parsed_text: Optional[str] = None

class ResumeResponse(ResumeBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True
